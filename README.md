# Waylead Assurance Churn Intelligence Suite

Welcome to the **Waylead Assurance Churn Intelligence Suite**, a comprehensive machine learning and exploratory analysis platform built for Waylead Assurance, a corporate insurance firm operating in Nigeria. 

This project investigates the behavioural and contractual drivers behind policyholder attrition (churn) and deploys a production-grade predictive pipeline to identify high-risk clients before they decide to bid us farewell.

---

## 📊 Analytical Discoveries & Executive Summary

Our exploratory analysis and predictive model have successfully isolated two primary, systemic churn drivers that actively leak revenue:

1. **The "Anniversary Shock" (Contractual Renewal)**: 
   During standard **Off-Cycle Months**, our customer base is highly stable, showing a low baseline churn risk of only **17.26%**. However, the moment a policyholder enters their **On-Renewal Window** (Months 12, 24, 36, 48, 60), the churn rate aggressively leaps to **47.75%**. This proves that customers are shopping around when receiving renewal quotes.
   
   ![Anniversary Shock Chart](reports/figures/anniversary_shock_charts.png)

2. **The Claim Denial Penalty (Operational Friction)**: 
   Claim processing is a critical customer loyalty touchpoint. When a claim is successfully **Settled**, customer churn drops to **19.70%** (lower than the no-claim baseline). However, an alarming **66.95% of policyholders whose claims were Denied immediately severed their relationship with Waylead**. Delayed claims also cause severe friction, spiking churn to **48.68%**.
   
   ![Behavioural Churn Chart](reports/figures/behavioural_churn_chart.png)

3. **Champion Predictive Model**:
   Our final deployed pipeline utilizes an **XGBoost Classifier** which achieves a superior ROC AUC of **0.658** and double the recall of our baseline Random Forest model (**28.46%** vs **14.62%**). This enables the retention team to proactively identify and engage vulnerable customers.
   
   ![Model Discrimination Power](reports/figures/model_discrimination_power.png)

---

## 📂 Project Directory Structure

The repository is organized as follows to separate configuration, raw data, exploratory notebooks, and production code:

```text
Waylead_assurance_churn_eda/
├── .venv/                      # Isolated Python virtual environment (Windows-calibrated)
├── data/                       # Dataset directory
│   └── waylead_insurance_churn.csv   # Active customer database (2,500 records)
├── deployment_assets/          # Deployed ML artifacts used by the inference engine
│   ├── waylead_scaler.pkl            # Serialised StandardScaler continuous feature transformer
│   └── waylead_xgb_model.json        # Serialised XGBoost champion classifier
├── notebooks/                  # Analytical research and verification sandboxes
│   ├── 01-eda.ipynb                  # Exploratory Data Analysis & Corporate Insights
│   ├── 02-prm.ipynb                  # Predictive Risk Modelling & ML Pipeline Training
│   ├── 03-pd.ipynb                   # Real-time Prediction Sandbox & Inference Verification
│   └── README.md                     # Notebook guidelines and style preferences
├── reports/                    # Generated charts and presentation visualisations
│   ├── figures/                      # Directory containing PNG charts
│   └── README.md                     # Figure index and detailed key findings
├── src/                        # Production-ready source code
│   ├── waylead_risk_assessment.py    # Main ChurnRiskAssessor inference engine class
│   ├── example_usage.py              # Example integration patterns and batch runs
│   ├── generate_waylead_data.py      # Reproducible dataset generator script
│   └── DEPLOYMENT_GUIDE.md           # API reference and production integration tips
├── .gitignore                  # Keeps Windows system files, caches, and .venv out of git
├── AGENTS.md                   # Behavioural rules and shortcuts for the AI assistant
├── README.md                   # This master production documentation guide
├── requirements.txt            # Python dependencies manifest
└── waylead_project_manifest.md # Dual-notebook project requirements and operational steps
```

---

## 🛠️ Environment Setup & Instantiation

This project is configured to run in an isolated Python virtual environment (`.venv`) on Windows. Follow these steps to prepare your local workspace:

### 1. Instantiate the Virtual Environment
Open PowerShell or Command Prompt at the project root folder and execute:

**In PowerShell:**
```powershell
# Create the standard virtual environment
python -m venv .venv

# Activate the virtual environment
.venv\Scripts\Activate.ps1
```

**In Command Prompt:**
```cmd
:: Create the standard virtual environment
python -m venv .venv

:: Activate the virtual environment
.venv\Scripts\activate.bat
```

### 2. Upgrade Package Manager & Install Dependencies
Once the virtual environment is activated (you should see `(.venv)` prepended to your command prompt), upgrade `pip` and install the certified project requirements:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## 🚀 Running Production Inference

The suite is equipped with a real-time risk assessment class, [ChurnRiskAssessor](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/src/waylead_risk_assessment.py#L30), which can score new customer profiles, classify their risk tier, and output actionable business recommendations.

### Execute Batch Test Command
To verify the inference engine and run a batch test across simulated low, elevated, and critical risk profiles, run the following command in your terminal:

```bash
python src/waylead_risk_assessment.py
```

### Execute Example Integration Patterns
To see how to import the class into your backend systems or write custom scoring loops, run the example usage script:

```bash
python src/example_usage.py
```

*For complete API documentation, Flask endpoint integrations, and risk thresholds, please review the [Deployment Guide](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/src/DEPLOYMENT_GUIDE.md).*
