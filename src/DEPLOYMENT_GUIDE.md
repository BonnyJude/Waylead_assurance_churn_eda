## Waylead Churn Risk Assessment Module - Deployment Guide

### Overview

The `waylead_risk_assessment.py` module provides production-ready inference capabilities for real-time customer churn risk assessment. It encapsulates the complete ML pipeline: model loading, data preprocessing, and risk scoring.

### Quick Start

#### 1. Import and Initialise

```python
from waylead_risk_assessment import ChurnRiskAssessor

# Initialise assessor (auto-discovers project root from deployment_assets)
assessor = ChurnRiskAssessor()
```

#### 2. Assess a Single Customer

```python
customer = {
    'Age': 34,
    'Tenure_Months': 23,
    'Monthly_Premium': 45000,
    'Claims_Filed': 1,
    'Gender': 'Male',
    'Location': 'Abuja',
    'Policy_Type': 'Auto',
    'Claim_Outcome': 'Denied'
}

risk_percentage, status, recommendation = assessor.assess(customer)
print(f"Risk: {risk_percentage:.2f}% | Status: {status}")
print(f"Recommendation: {recommendation}")
```

#### 3. Run Batch Tests

```bash
python src/waylead_risk_assessment.py
```

### API Reference

#### `ChurnRiskAssessor` Class

##### Constructor
```python
ChurnRiskAssessor(project_root=None)
```

**Parameters:**
- `project_root` (Path, optional): Path to project root. If None, auto-discovers from `deployment_assets` folder.

**Raises:**
- `FileNotFoundError`: If deployment assets cannot be located.

##### `assess()` Method
```python
assess(customer_profile: Dict) -> Tuple[float, str, str]
```

**Parameters:**
- `customer_profile` (Dict): Customer data with required keys:
  - **Numerical**: `Age`, `Tenure_Months`, `Monthly_Premium`, `Claims_Filed`
  - **Categorical**: `Gender`, `Location`, `Policy_Type`, `Claim_Outcome`

**Returns:**
- Tuple of `(risk_percentage, status, recommendation)`:
  - `risk_percentage` (float): Churn probability 0–100
  - `status` (str): 'CRITICAL RISK' | 'ELEVATED RISK' | 'STABLE'
  - `recommendation` (str): Actionable business recommendation

**Raises:**
- `ValueError`: If required fields are missing or invalid.

### Example Integration with Flask API

```python
from flask import Flask, request, jsonify
from waylead_risk_assessment import ChurnRiskAssessor

app = Flask(__name__)
assessor = ChurnRiskAssessor()

@app.route('/api/assess_risk', methods=['POST'])
def assess_risk():
    """Real-time churn risk assessment endpoint."""
    try:
        customer_data = request.get_json()
        risk_pct, status, recommendation = assessor.assess(customer_data)
        
        return jsonify({
            'risk_percentage': round(risk_pct, 2),
            'status': status,
            'recommendation': recommendation,
            'success': True
        })
    except ValueError as e:
        return jsonify({'error': str(e), 'success': False}), 400
    except Exception as e:
        return jsonify({'error': 'Internal server error', 'success': False}), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
```

### Risk Classification Thresholds

| Risk Percentage | Status | Action |
|---|---|---|
| ≥ 70% | CRITICAL RISK | Immediate account manager outreach + loyalty concessions |
| 40–70% | ELEVATED RISK | Pre-emptive satisfaction check-in campaign |
| < 40% | STABLE | Standard operations |

### Required Fields Reference

#### Categorical Values

| Field | Valid Values | Example |
|---|---|---|
| `Gender` | 'Male', 'Female' | 'Male' |
| `Location` | 'Abuja', 'Lagos', 'Enugu', 'Kano', 'Port Harcourt' | 'Abuja' |
| `Policy_Type` | 'Auto', 'Home', 'Health' | 'Auto' |
| `Claim_Outcome` | 'Denied', 'Settled', 'No Claim Filed' | 'Denied' |

#### Numerical Ranges (Expected)

| Field | Type | Typical Range |
|---|---|---|
| `Age` | int | 18–80 |
| `Tenure_Months` | int | 0–60 |
| `Monthly_Premium` | float | 10,000–100,000 |
| `Claims_Filed` | int | 0–5 |

### Logging

The module logs all operations with timestamps. Adjust log level via:

```python
import logging
logging.getLogger('waylead_risk_assessment').setLevel(logging.DEBUG)
```

### Error Handling

```python
from waylead_risk_assessment import ChurnRiskAssessor

assessor = ChurnRiskAssessor()

try:
    risk_pct, status, rec = assessor.assess(customer_data)
except ValueError as e:
    print(f"Invalid profile: {e}")
except FileNotFoundError as e:
    print(f"Missing model assets: {e}")
except Exception as e:
    print(f"Unexpected error: {e}")
```

### Notes for Production

1. **Initialise Once**: Create the `ChurnRiskAssessor` once at application startup, not per request.
2. **Model Freshness**: Re-export and update `deployment_assets/` when retraining models.
3. **Scaling**: For high-throughput scenarios, consider batch prediction via `model.predict_proba()` on vectorised DataFrames.
4. **Monitoring**: Track assessment latency, error rates, and prediction distribution in production.

### Troubleshooting

**Q: FileNotFoundError for deployment_assets?**
- A: Ensure you run from the project root or pass the correct `project_root` path.

**Q: ValueError for missing fields?**
- A: Check all required fields are present and use correct categorical values (see Reference).

**Q: Module runs but predictions seem off?**
- A: Verify the scaler and model files are from the same training run (02-prm notebook).
