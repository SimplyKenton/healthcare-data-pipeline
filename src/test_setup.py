"""
Healthcare Data Pipeline - Setup Test
This script verifies our environment is working correctly.
"""

import pandas as pd
import requests


def check_setup():
    """Verify all packages are installed correctly."""
    print("=" * 50)
    print("Healthcare Data Pipeline - Environment Check")
    print("=" * 50)
    
    # Check pandas
    print(f"\n✓ pandas version: {pd.__version__}")
    
    # Check requests
    print(f"✓ requests version: {requests.__version__}")
    
    # Test pandas with sample healthcare data
    sample_data = {
        "patient_id": [1, 2, 3],
        "diagnosis": ["Diabetes", "Hypertension", "Asthma"],
        "cost": [1500, 800, 1200]
    }
    
    df = pd.DataFrame(sample_data)
    print(f"\n✓ Sample DataFrame created successfully:")
    print(df)
    
    # Test requests can reach the internet
    try:
        response = requests.get("https://data.cms.gov", timeout=5)
        print(f"\n✓ CMS API reachable (Status: {response.status_code})")
    except requests.exceptions.RequestException as e:
        print(f"\n✗ Could not reach CMS API: {e}")
    
    print("\n" + "=" * 50)
    print("Setup complete! Ready to build the pipeline.")
    print("=" * 50)


if __name__ == "__main__":
    check_setup()
