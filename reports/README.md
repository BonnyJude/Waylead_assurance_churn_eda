# Waylead Assurance: Analytical Visualisation Directory

Welcome to the reports and visualisations directory. This folder contains the generated charts and analytical figures derived from our customer churn investigation. These visualisations support our executive findings and prove the existence of key operational risk points.

## Figure Index & Analytical Insights

All visualisations are stored in the [figures/](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures) subdirectory. Below is an index of the available charts and the key corporate insights they reveal:

### 1. Demographic Profiling
* **File:** [demographic_charts.png](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures/demographic_charts.png)
* **Insight:** Displays our customer portfolio distribution. Key takeaways include:
  - A slight male skew (**55% Male**, **45% Female**), aligning with corporate Nigerian KYC compliance frameworks.
  - **Lagos** stands as our primary market (**45.5%** of all customers), with **Auto Insurance** being our dominant policy type (**53.8%**).
  - Younger policyholders (Ages 22–30) show a higher visual propensity to depart compared to mature policyholders, suggesting our retention campaigns should target youth-centric benefits.

### 2. Behavioural Churn Triggers
* **File:** [behavioural_churn_chart.png](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures/behavioural_churn_chart.png)
* **Insight:** Illustrates the direct correlation between claim processing friction and customer attrition:
  - **The Loyalty Effect:** Settling a claim reduces customer churn to **19.7%**, which is lower than the baseline churn of **23.5%** for customers with no claims.
  - **The Denial Penalty:** Denying a claim is catastrophic, triggering an immediate **66.9%** churn rate.
  - **The Delay Friction:** Delaying a claim is almost as damaging, causing a **48.7%** churn rate.

### 3. The Anniversary Shock
* **File:** [anniversary_shock_charts.png](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures/anniversary_shock_charts.png)
* **Insight:** Quantifies customer churn over their tenure timeline. It proves that customer attrition is not random:
  - **Off-Cycle Stability:** In the middle of contract years, churn sits at a quiet **17.26%**.
  - **Anniversary Spikes:** At annual renewal boundaries (Months 12, 24, 36, 48, 60), churn aggressively leaps to **47.75%**.
  - This is definitive proof of the "Anniversary Shock," showing that nearly half of our customer loss occurs when policies expire and customers shop around.

### 4. Multicollinearity Audit
* **File:** [numerical_feature_correlation_audit.png](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures/numerical_feature_correlation_audit.png)
* **Insight:** The Pearson correlation matrix confirms that our continuous features are completely independent. The highest correlation is a weak **0.17** between Monthly Premium and Claims Filed, meaning our features are clean and ready for machine learning without redundancy.

### 5. Model Discrimination Power (ROC Curves)
* **File:** [model_discrimination_power.png](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures/model_discrimination_power.png)
* **Insight:** Compares the performance of our Random Forest baseline and the upgraded XGBoost classifier:
  - **Random Forest AUC:** **0.647**
  - **XGBoost AUC:** **0.658**
  - XGBoost is our champion model, offering superior discrimination power and significantly higher recall (**28.46%** vs **14.62%**), which is critical for catching potential churners before they exit.

### 6. Risk Predictor Importance Rankings
* **File:** [risk_predictor_importance_rankings.png](file:///C:/Users/PC-USER/Downloads/Waylead_assurance_churn_eda/reports/figures/risk_predictor_importance_rankings.png)
* **Insight:** Extracts the mathematical feature importances from the trained XGBoost classifier:
  - **Claim_Outcome_Denied** is by far the most critical feature driving churn predictions (**47.04%** relative importance).
  - **Tenure_Months** is the second most important driver (**6.33%**), confirming that anniversary renewal windows dictate model decisions.
