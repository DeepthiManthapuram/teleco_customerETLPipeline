import os
import pandas as pd

def extract_data():
    # Get project root directory
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, "data", "raw")
    os.makedirs(data_dir, exist_ok=True)

    # 🔽 CHANGE THIS: Load your own dataset
    source_path = r"C:\Users\deept\OneDrive\Desktop\archive\WA_Fn-UseC_-Telco-Customer-Churn.csv"

    # Read local CSV file
    df = pd.read_csv(source_path)

    # Save into ETL raw folder
    raw_path = os.path.join(data_dir, "telco_raw.csv")
    df.to_csv(raw_path, index=False)

    print(f"✅ Data extracted and saved at: {raw_path}")
    return raw_path

if __name__ == "__main__":
    extract_data()
