"""
Example usage patterns for the Waylead Churn Risk Assessment module.

This script demonstrates common ways to integrate and use the ChurnRiskAssessor
in production environments.
"""

from waylead_risk_assessment import ChurnRiskAssessor


def example_single_assessment():
    """Example 1: Assess a single customer."""
    print("\n" + "=" * 70)
    print("EXAMPLE 1: Single Customer Assessment")
    print("=" * 70)
    
    assessor = ChurnRiskAssessor()
    
    customer = {
        'Age': 42,
        'Tenure_Months': 48,
        'Monthly_Premium': 75000,
        'Claims_Filed': 0,
        'Gender': 'Female',
        'Location': 'Lagos',
        'Policy_Type': 'Home',
        'Claim_Outcome': 'No Claim Filed'
    }
    
    risk_pct, status, recommendation = assessor.assess(customer)
    
    print(f"\nCustomer Profile:")
    print(f"  Age: {customer['Age']}, Location: {customer['Location']}")
    print(f"  Tenure: {customer['Tenure_Months']} months, Premium: NGN {customer['Monthly_Premium']:,}")
    print(f"  Claims Filed: {customer['Claims_Filed']}, Claim Outcome: {customer['Claim_Outcome']}")
    print(f"\nAssessment Result:")
    print(f"  Risk Score: {risk_pct:.2f}%")
    print(f"  Classification: {status}")
    print(f"  Recommendation: {recommendation}")


def example_batch_assessment_from_list():
    """Example 2: Assess multiple customers from a list."""
    print("\n" + "=" * 70)
    print("EXAMPLE 2: Batch Assessment from List")
    print("=" * 70)
    
    assessor = ChurnRiskAssessor()
    
    customers = [
        {
            'name': 'Chinedu Okafor',
            'Age': 29, 'Tenure_Months': 6, 'Monthly_Premium': 28000,
            'Claims_Filed': 3, 'Gender': 'Male', 'Location': 'Abuja',
            'Policy_Type': 'Auto', 'Claim_Outcome': 'Denied'
        },
        {
            'name': 'Amara Adeyemi',
            'Age': 55, 'Tenure_Months': 84, 'Monthly_Premium': 95000,
            'Claims_Filed': 1, 'Gender': 'Female', 'Location': 'Port Harcourt',
            'Policy_Type': 'Home', 'Claim_Outcome': 'Settled'
        },
        {
            'name': 'Kofi Mensah',
            'Age': 38, 'Tenure_Months': 19, 'Monthly_Premium': 52000,
            'Claims_Filed': 2, 'Gender': 'Male', 'Location': 'Kano',
            'Policy_Type': 'Auto', 'Claim_Outcome': 'Settled'
        }
    ]
    
    print(f"\nAssessing {len(customers)} customers...\n")
    results = []
    
    for customer_dict in customers:
        name = customer_dict.pop('name')
        risk_pct, status, rec = assessor.assess(customer_dict)
        results.append({'name': name, 'risk': risk_pct, 'status': status})
        print(f"  {name:20s} | Risk: {risk_pct:6.2f}% | Status: {status}")
    
    # Summary
    critical = sum(1 for r in results if r['status'] == 'CRITICAL RISK')
    elevated = sum(1 for r in results if r['status'] == 'ELEVATED RISK')
    stable = sum(1 for r in results if r['status'] == 'STABLE')
    
    print(f"\nSummary:")
    print(f"  CRITICAL RISK: {critical} | ELEVATED RISK: {elevated} | STABLE: {stable}")


def example_error_handling():
    """Example 3: Proper error handling."""
    print("\n" + "=" * 70)
    print("EXAMPLE 3: Error Handling")
    print("=" * 70)
    
    assessor = ChurnRiskAssessor()
    
    # Missing required field
    incomplete_customer = {
        'Age': 35,
        'Tenure_Months': 24,
        'Monthly_Premium': 45000,
        'Claims_Filed': 1,
        # Missing 'Gender', 'Location', 'Policy_Type', 'Claim_Outcome'
    }
    
    print("\nTest 1: Missing required fields")
    try:
        assessor.assess(incomplete_customer)
    except ValueError as e:
        print(f"  ✓ Caught expected error: {str(e)[:80]}...")
    
    # Invalid categorical value
    invalid_customer = {
        'Age': 35,
        'Tenure_Months': 24,
        'Monthly_Premium': 45000,
        'Claims_Filed': 1,
        'Gender': 'Other',  # Invalid value
        'Location': 'Abuja',
        'Policy_Type': 'Auto',
        'Claim_Outcome': 'Denied'
    }
    
    print("\nTest 2: Proceed with invalid categorical (one-hot encoding will handle it)")
    try:
        risk_pct, status, rec = assessor.assess(invalid_customer)
        print(f"  ✓ Assessment completed: Risk {risk_pct:.2f}%")
        print(f"    (Unexpected values are treated as missing categories)")
    except Exception as e:
        print(f"  Error: {str(e)}")


def example_risk_segmentation():
    """Example 4: Segment customers by risk level."""
    print("\n" + "=" * 70)
    print("EXAMPLE 4: Risk-Based Customer Segmentation")
    print("=" * 70)
    
    assessor = ChurnRiskAssessor()
    
    # Simulate customer database
    customers_db = [
        {'id': 'C001', 'Age': 26, 'Tenure_Months': 11, 'Monthly_Premium': 52000, 'Claims_Filed': 2, 'Gender': 'Male', 'Location': 'Abuja', 'Policy_Type': 'Auto', 'Claim_Outcome': 'Denied'},
        {'id': 'C002', 'Age': 48, 'Tenure_Months': 34, 'Monthly_Premium': 31000, 'Claims_Filed': 1, 'Gender': 'Female', 'Location': 'Lagos', 'Policy_Type': 'Home', 'Claim_Outcome': 'Settled'},
        {'id': 'C003', 'Age': 34, 'Tenure_Months': 23, 'Monthly_Premium': 45000, 'Claims_Filed': 1, 'Gender': 'Male', 'Location': 'Abuja', 'Policy_Type': 'Auto', 'Claim_Outcome': 'Denied'},
        {'id': 'C004', 'Age': 52, 'Tenure_Months': 72, 'Monthly_Premium': 85000, 'Claims_Filed': 0, 'Gender': 'Female', 'Location': 'Lagos', 'Policy_Type': 'Health', 'Claim_Outcome': 'No Claim Filed'},
        {'id': 'C005', 'Age': 31, 'Tenure_Months': 18, 'Monthly_Premium': 38000, 'Claims_Filed': 2, 'Gender': 'Male', 'Location': 'Kano', 'Policy_Type': 'Auto', 'Claim_Outcome': 'Settled'},
    ]
    
    segments = {'CRITICAL RISK': [], 'ELEVATED RISK': [], 'STABLE': []}
    
    print(f"\nSegmenting {len(customers_db)} customers by risk...\n")
    
    for customer in customers_db:
        cust_id = customer.pop('id')
        risk_pct, status, _ = assessor.assess(customer)
        segments[status].append({'id': cust_id, 'risk': risk_pct})
    
    for segment, customers_in_segment in segments.items():
        print(f"{segment}: {len(customers_in_segment)} customers")
        for c in customers_in_segment:
            print(f"    - {c['id']}: {c['risk']:.2f}%")
    
    # Business actions by segment
    print(f"\nRecommended Actions:")
    print(f"  CRITICAL RISK ({len(segments['CRITICAL RISK'])}): Priority outreach this week")
    print(f"  ELEVATED RISK ({len(segments['ELEVATED RISK'])}): Send check-in survey")
    print(f"  STABLE ({len(segments['STABLE'])}): Standard operations")


if __name__ == '__main__':
    print("\n" + "=" * 70)
    print("WAYLEAD CHURN RISK ASSESSMENT - USAGE EXAMPLES")
    print("=" * 70)
    
    example_single_assessment()
    example_batch_assessment_from_list()
    example_error_handling()
    example_risk_segmentation()
    
    print("\n" + "=" * 70)
    print("Examples completed successfully!")
    print("=" * 70 + "\n")
