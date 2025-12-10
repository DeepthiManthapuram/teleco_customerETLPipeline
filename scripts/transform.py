import os
import pandas as pd

def transform_data(raw_path):

    # ---------------------------------------------------
    # 1. Create staged directory
    # ---------------------------------------------------
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    staged_dir = os.path.join(base_dir, "data", "staged")
    os.makedirs(staged_dir, exist_ok=True)

    # ---------------------------------------------------
    # 2. Load raw dataset
    # ---------------------------------------------------
    df = pd.read_csv(raw_path)

    # ---------------------------------------------------
    # 3. Clean missing / incorrect values
    # ---------------------------------------------------

    # Convert TotalCharges to numeric (spaces -> NaN)
    df["TotalCharges"] = pd.to_numeric(df["TotalCharges"], errors="coerce")

    # Fill missing numeric values with median
    num_cols = ["tenure", "MonthlyCharges", "TotalCharges"]
    for col in num_cols:
        df[col] = df[col].fillna(df[col].median())

    # Fill missing categorical values with "Unknown"
    cat_cols = df.select_dtypes(include=["object"]).columns
    for col in cat_cols:
        df[col] = df[col].fillna("Unknown")

    # ---------------------------------------------------
    # 4. Feature Engineering
    # ---------------------------------------------------

    # Tenure group
    df["tenure_group"] = df["tenure"].apply(
        lambda t: "New" if t <= 12 else
                  "Regular" if t <= 36 else
                  "Loyal" if t <= 60 else
                  "Champion"
    )

    # Monthly charge segment
    df["monthly_charge_segment"] = df["MonthlyCharges"].apply(
        lambda x: "Low" if x < 30 else
                  "Medium" if x <= 70 else
                  "High"
    )

    # Internet Service flag
    df["has_internet_service"] = df["InternetService"].map({
        "DSL": 1,
        "Fiber optic": 1,
        "No": 0
    })

    # Multi-line user
    df["is_multi_line_user"] = df["MultipleLines"].apply(lambda x: 1 if x == "Yes" else 0)

    # Contract type encoded
    df["contract_type_code"] = df["Contract"].map({
        "Month-to-month": 0,
        "One year": 1,
        "Two year": 2
    })

    # ---------------------------------------------------
    # 5. Drop unnecessary columns
    # ---------------------------------------------------
    df = df.drop(columns=["customerID", "gender"], errors="ignore")

    # ---------------------------------------------------
    # 6. Save transformed dataset
    # ---------------------------------------------------
    staged_path = os.path.join(staged_dir, "churn_transformed.csv")
    df.to_csv(staged_path, index=False)

    print(f"✅ Data transformed and saved at: {staged_path}")
    return staged_path


# Run standalone
if __name__ == "__main__":
    from extract import extract_data
    raw_path = extract_data()
    transform_data(raw_path)
