import os
import pandas as pd
import numpy as np

def generate_authentic_insurance_churn(num_rows=2500, seed=42):
    """
    Generates a high-fidelity dataset simulating customer churn behaviour at Waylead Assurance.
    
    This simulation is calibrated to reflect typical Nigerian corporate insurance trends.
    We have prioritised realistic customer demographics and operational friction points, 
    such as claim denials or anniversary shocks, which tend to trigger rather emotional
    customer departures.
    """
    np.random.seed(seed)
    
    ids = [f"WL-{i:04d}" for i in range(1, num_rows + 1)]
    ages = np.random.randint(22, 65, size=num_rows)
    # 55% Male, 45% Female - reflecting your corporate Nigeria adjustment
    genders = np.random.choice(['Male', 'Female'], size=num_rows, p=[0.55, 0.45])
    locations = np.random.choice(['Lagos', 'Abuja', 'Port Harcourt', 'Kano', 'Enugu'], size=num_rows, p=[0.45, 0.25, 0.15, 0.10, 0.05])
    policy_types = np.random.choice(['Auto', 'Health', 'Home'], size=num_rows, p=[0.55, 0.30, 0.15])
    
    # Real-world tenure distribution: Continuous months, higher concentration in early months
    # Using a geometric-style decay simulation to prevent unrealistically round baseline percentages
    tenure_months = np.random.geometric(p=0.035, size=num_rows)
    tenure_months = np.clip(tenure_months, 1, 60) # Capped at 5 years (60 months)
    
    base_premiums = {'Auto': 22000, 'Health': 35000, 'Home': 55000}
    claims_filed = np.random.choice([0, 1, 2, 3], size=num_rows, p=[0.60, 0.28, 0.10, 0.02])
    
    claim_outcomes = []
    for claims in claims_filed:
        if claims == 0:
            claim_outcomes.append('No Claim Filed')
        else:
            claim_outcomes.append(np.random.choice(['Settled', 'Delayed', 'Denied'], p=[0.72, 0.18, 0.10]))
            
    monthly_premiums = []
    for i in range(num_rows):
        premium = base_premiums[policy_types[i]]
        if ages[i] > 45:
            premium *= 0.92 # Loyalty/mature discount
        if claims_filed[i] >= 2:
            premium *= 1.30 # Risk penalty
        if claim_outcomes[i] == 'Denied':
            premium *= 1.10 # Operational administrative pricing adjustment
        monthly_premiums.append(int(premium))

    churn_labels = []
    for i in range(num_rows):
        churn_risk = 0.14
        
        # Anniversary friction points (Month 12, 24, 36, 48 renewal cycles)
        if tenure_months[i] in [11, 12, 13, 23, 24, 25, 35, 36, 47, 48, 59, 60]:
            churn_risk += 0.28
        if claim_outcomes[i] == 'Denied':
            churn_risk += 0.48
        elif claim_outcomes[i] == 'Delayed':
            churn_risk += 0.22
        elif claim_outcomes[i] == 'Settled':
            churn_risk -= 0.06
        if ages[i] < 32:
            churn_risk += 0.08
            
        churn_risk = min(max(churn_risk, 0.0), 1.0)
        churn_labels.append(np.random.choice(['Yes', 'No'], p=[churn_risk, 1 - churn_risk]))

    df_waylead = pd.DataFrame({
        'Customer_ID': ids,
        'Age': ages,
        'Gender': genders,
        'Location': locations,
        'Policy_Type': policy_types,
        'Tenure_Months': tenure_months,
        'Monthly_Premium': monthly_premiums,
        'Claims_Filed': claims_filed,
        'Claim_Outcome': claim_outcomes,
        'Churn': churn_labels
    })
    
    # Construct relative path to the data folder and save the dataset
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(script_dir, "..", "data")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "waylead_insurance_churn.csv")
    
    df_waylead.to_csv(output_path, index=False)
    print(f"Waylead Assurance Dataset Active: {num_rows} rows saved to CSV at {output_path}.")
    return df_waylead

if __name__ == "__main__":
    df_waylead = generate_authentic_insurance_churn()