"""
Waylead Assurance Churn Risk Assessment Module

This module provides a production-ready inference pipeline for real-time customer churn risk
assessment using pre-trained XGBoost and StandardScaler models.

Usage:
    from waylead_risk_assessment import ChurnRiskAssessor

    assessor = ChurnRiskAssessor()
    risk_percentage, status, recommendation = assessor.assess(customer_profile)
"""

import logging
import pickle
from pathlib import Path
from typing import Dict, Tuple

import pandas as pd
from xgboost import XGBClassifier

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class ChurnRiskAssessor:
    """
    Orchestrates churn risk assessment using deployed ML pipeline assets.
    
    This class encapsulates the full inference workflow: loading serialized models,
    preprocessing customer data, and generating risk scores with actionable recommendations.
    """
    
    # Expected feature schema from the trained model
    EXPECTED_FEATURES = [
        'Age', 'Tenure_Months', 'Monthly_Premium', 'Claims_Filed',
        'Gender_Male',
        'Location_Enugu', 'Location_Kano', 'Location_Lagos', 'Location_Port Harcourt',
        'Policy_Type_Health', 'Policy_Type_Home',
        'Claim_Outcome_Denied', 'Claim_Outcome_No Claim Filed', 'Claim_Outcome_Settled'
    ]
    
    # Required input fields in customer profile
    REQUIRED_FIELDS = {
        'numerical': ['Age', 'Tenure_Months', 'Monthly_Premium', 'Claims_Filed'],
        'categorical': ['Gender', 'Location', 'Policy_Type', 'Claim_Outcome']
    }
    
    # Risk thresholds for classification
    CRITICAL_THRESHOLD = 70.0
    ELEVATED_THRESHOLD = 40.0
    
    def __init__(self, project_root: Path = None):
        """
        Initialise the ChurnRiskAssessor and load pipeline assets.
        
        Args:
            project_root: Path to the project root. If None, auto-discovers from deployment_assets.
        
        Raises:
            FileNotFoundError: If scaler or model assets cannot be located.
        """
        if project_root is None:
            project_root = self._find_project_root()
        else:
            project_root = Path(project_root)
        
        self.project_root = project_root
        self.scaler, self.model = self._load_pipeline()
        logger.info(f"Churn Risk Assessor initialised with project root: {project_root}")
    
    @staticmethod
    def _find_project_root(start_path: Path = None) -> Path:
        """
        Locate project root by searching for 'deployment_assets' folder.
        
        Args:
            start_path: Starting directory for search. Defaults to current working directory.
        
        Returns:
            Path to the project root directory.
        
        Raises:
            FileNotFoundError: If deployment_assets cannot be found.
        """
        start_path = Path(start_path or Path.cwd()).resolve()
        for candidate in [start_path] + list(start_path.parents):
            if (candidate / 'deployment_assets').exists():
                return candidate
        raise FileNotFoundError(
            "Could not locate 'deployment_assets' folder. "
            "Ensure you are running from the project root or specify project_root explicitly."
        )
    
    def _load_pipeline(self) -> Tuple:
        """
        Load serialised scaler and model assets.
        
        Returns:
            Tuple of (scaler, model).
        
        Raises:
            FileNotFoundError: If either asset is missing.
        """
        scaler_path = self.project_root / 'deployment_assets' / 'waylead_scaler.pkl'
        model_path = self.project_root / 'deployment_assets' / 'waylead_xgb_model.json'
        
        if not scaler_path.exists():
            raise FileNotFoundError(
                f"Scaler asset missing at {scaler_path}. "
                "Please run the 02-prm notebook to export pipeline files."
            )
        if not model_path.exists():
            raise FileNotFoundError(
                f"Model asset missing at {model_path}. "
                "Please run the 02-prm notebook to export pipeline files."
            )
        
        with open(scaler_path, 'rb') as sf:
            scaler = pickle.load(sf)
        logger.info(f"Loaded scaler from {scaler_path}")
        
        model = XGBClassifier()
        model.load_model(str(model_path))
        logger.info(f"Loaded model from {model_path}")
        
        return scaler, model
    
    @staticmethod
    def _validate_profile(raw_data: Dict) -> None:
        """
        Validate that customer profile contains all required fields.
        
        Args:
            raw_data: Customer profile dictionary.
        
        Raises:
            ValueError: If any required field is missing.
        """
        missing_numerical = [
            field for field in ChurnRiskAssessor.REQUIRED_FIELDS['numerical']
            if field not in raw_data
        ]
        missing_categorical = [
            field for field in ChurnRiskAssessor.REQUIRED_FIELDS['categorical']
            if field not in raw_data
        ]
        
        if missing_numerical or missing_categorical:
            raise ValueError(
                f"Missing required fields: numerical={missing_numerical}, "
                f"categorical={missing_categorical}. "
                f"Provided: {list(raw_data.keys())}"
            )
    
    def _preprocess(self, raw_data: Dict) -> pd.DataFrame:
        """
        Transform raw customer profile into model-ready feature matrix.
        
        Args:
            raw_data: Customer profile with all required fields.
        
        Returns:
            Feature matrix aligned with training schema.
        
        Raises:
            ValueError: If categorical encoding produces misaligned columns.
        """
        self._validate_profile(raw_data)
        
        # Create single-row DataFrame
        df_input = pd.DataFrame([raw_data], index=[0])
        
        # Scale numerical features
        numerical_cols = self.REQUIRED_FIELDS['numerical']
        df_input[numerical_cols] = self.scaler.transform(df_input[numerical_cols])
        
        # Encode categorical features
        categorical_cols = self.REQUIRED_FIELDS['categorical']
        df_encoded = pd.get_dummies(df_input, columns=categorical_cols)
        
        # Align schema: add missing columns and reorder
        for col in self.EXPECTED_FEATURES:
            if col not in df_encoded.columns:
                df_encoded[col] = 0
        
        df_encoded = df_encoded.reindex(columns=self.EXPECTED_FEATURES, fill_value=0)
        
        # Convert dummy columns to integers
        dummy_cols = [col for col in self.EXPECTED_FEATURES if col not in numerical_cols]
        df_encoded[dummy_cols] = df_encoded[dummy_cols].astype(int)
        
        return df_encoded
    
    def assess(self, customer_profile: Dict) -> Tuple[float, str, str]:
        """
        Assess churn risk for a single customer.
        
        Args:
            customer_profile: Dictionary with keys:
                - Age (int)
                - Tenure_Months (int)
                - Monthly_Premium (float)
                - Claims_Filed (int)
                - Gender (str): 'Male' or 'Female'
                - Location (str): e.g., 'Abuja', 'Lagos', 'Enugu', 'Kano', 'Port Harcourt'
                - Policy_Type (str): e.g., 'Auto', 'Home', 'Health'
                - Claim_Outcome (str): e.g., 'Denied', 'Settled', 'No Claim Filed'
        
        Returns:
            Tuple of (risk_percentage, status, recommendation):
                - risk_percentage (float): Predicted churn probability (0-100).
                - status (str): Risk classification.
                - recommendation (str): Recommended action.
        
        Raises:
            ValueError: If customer profile is invalid or incomplete.
        """
        try:
            processed_features = self._preprocess(customer_profile)
            risk_probability = self.model.predict_proba(processed_features)[0, 1]
            risk_percentage = risk_probability * 100
            
            # Classify risk and generate recommendation
            if risk_percentage >= self.CRITICAL_THRESHOLD:
                status = "CRITICAL RISK"
                recommendation = (
                    "Immediate account manager outreach. Issue loyalty renewal concession credits."
                )
            elif risk_percentage >= self.ELEVATED_THRESHOLD:
                status = "ELEVATED RISK"
                recommendation = "Enroll customer in a pre-emptive satisfaction check-in campaign."
            else:
                status = "STABLE"
                recommendation = "Standard billing operations. Maintain current relationship pipeline."
            
            logger.info(
                f"Risk assessment completed: Age={customer_profile.get('Age')}, "
                f"Location={customer_profile.get('Location')}, "
                f"Risk={risk_percentage:.2f}%, Status={status}"
            )
            
            return risk_percentage, status, recommendation
        
        except Exception as e:
            logger.error(f"Assessment failed: {str(e)}", exc_info=True)
            raise


def main():
    """
    CLI entry point for batch assessment and testing.
    """
    import json
    import sys
    
    # Example: Load test profiles and assess
    test_profiles = {
        "high_risk": {
            'Age': 26, 'Tenure_Months': 11, 'Monthly_Premium': 52000.0,
            'Claims_Filed': 2, 'Gender': 'Male', 'Location': 'Abuja',
            'Policy_Type': 'Auto', 'Claim_Outcome': 'Denied'
        },
        "low_risk": {
            'Age': 48, 'Tenure_Months': 34, 'Monthly_Premium': 31000.0,
            'Claims_Filed': 1, 'Gender': 'Female', 'Location': 'Lagos',
            'Policy_Type': 'Home', 'Claim_Outcome': 'Settled'
        },
        "moderate_risk": {
            'Age': 34, 'Tenure_Months': 23, 'Monthly_Premium': 45000,
            'Claims_Filed': 1, 'Gender': 'Male', 'Location': 'Abuja',
            'Policy_Type': 'Auto', 'Claim_Outcome': 'Denied'
        }
    }
    
    try:
        assessor = ChurnRiskAssessor()
        print("\n" + "=" * 70)
        print("WAYLEAD ASSURANCE CHURN RISK ASSESSMENT - BATCH TEST")
        print("=" * 70 + "\n")
        
        results = {}
        for profile_name, profile in test_profiles.items():
            risk_pct, status, recommendation = assessor.assess(profile)
            results[profile_name] = {
                'risk_percentage': round(risk_pct, 2),
                'status': status,
                'recommendation': recommendation
            }
            
            print(f"Profile: {profile_name.upper()}")
            print(f"  Risk Score: {risk_pct:.2f}%")
            print(f"  Status: {status}")
            print(f"  Action: {recommendation}\n")
        
        print("=" * 70)
        print("Assessment completed successfully.")
        print("=" * 70)
        
        return 0
    
    except Exception as e:
        logger.error(f"Batch assessment failed: {str(e)}", exc_info=True)
        print(f"\nERROR: {str(e)}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    exit(main())
