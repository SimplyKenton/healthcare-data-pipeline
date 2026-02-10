"""
Healthcare Data Pipeline - Extract Module
Fetches hospital data from CMS (Centers for Medicare & Medicaid Services)
"""

import requests
import pandas as pd
from pathlib import Path


class HospitalDataExtractor:
    """Extracts hospital data from CMS."""
    
    # Direct CSV download URL for Hospital General Information
    HOSPITAL_CSV_URL = "https://data.nber.org/compare/hospital/2025/2/hospital_general_information.csv"
    
    def __init__(self, output_dir: str = "data"):
        """
        Initialize the extractor.
        
        Args:
            output_dir: Directory to save extracted data
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
    
    def fetch_hospital_data(self) -> pd.DataFrame:
        """
        Fetch hospital data from CMS.
        
        Returns:
            DataFrame containing hospital data
        """
        print("Fetching hospital data from CMS...")
        print(f"URL: {self.HOSPITAL_CSV_URL[:50]}...")
        
        try:
            # Read CSV directly from URL
            df = pd.read_csv(self.HOSPITAL_CSV_URL)
            print(f"✓ Successfully fetched {len(df)} hospital records")
            return df
            
        except Exception as e:
            print(f"✗ Error fetching data: {e}")
            raise
    
    def save_raw_data(self, df: pd.DataFrame, filename: str = "hospitals_raw.csv") -> Path:
        """
        Save raw data to CSV file.
        
        Args:
            df: DataFrame to save
            filename: Output filename
            
        Returns:
            Path to saved file
        """
        output_path = self.output_dir / filename
        df.to_csv(output_path, index=False)
        print(f"✓ Saved raw data to {output_path}")
        return output_path


def main():
    """Main function to run extraction."""
    print("=" * 60)
    print("Healthcare Data Pipeline - Extract")
    print("=" * 60)
    
    # Create extractor and fetch data
    extractor = HospitalDataExtractor()
    df = extractor.fetch_hospital_data()
    
    # Show a preview
    print(f"\n📊 Data Preview:")
    print(f"Total Records: {len(df)}")
    print(f"Total Columns: {len(df.columns)}")
    print(f"\nColumns:")
    for col in df.columns:
        print(f"  - {col}")
    
    print(f"\n🔍 First 3 rows:")
    print(df.head(3).to_string())
    
    # Save the raw data
    extractor.save_raw_data(df)
    
    print("\n" + "=" * 60)
    print("✅ Extraction complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()