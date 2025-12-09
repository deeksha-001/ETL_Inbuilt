import os
import pandas as pd
from extract_titanic import extract_data

def transformed_data(raw_path):
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    staged_dir = os.path.join(base_dir, "data", "staged")
    os.makedirs(staged_dir, exist_ok=True)

    df = pd.read_csv(raw_path)

    # Handle missing values
    numeric_cols = ["age", "fare"]
    for col in numeric_cols:
        df[col] = df[col].fillna(df[col].median())

    df["embarked"] = df["embarked"].fillna(df["embarked"].mode()[0])

    # Feature Engineering
    df["family_size"] = df["sibsp"] + df["parch"] + 1
    df["fare_per_age"] = df["fare"] / df["age"]
    df["is_female"] = (df["sex"] == "female").astype(int)

    # Keep only required columns
    df = df[[
        "survived", "pclass", "sex", "age", "sibsp", "parch", "fare", "embarked",
        "family_size", "fare_per_age", "is_female"
    ]]

    staged_path = os.path.join(staged_dir, "titanic_transformed.csv")
    df.to_csv(staged_path, index=False)
    print(f"Data transformed and saved at: {staged_path}")
    return staged_path


if __name__ == "__main__":
    raw_path = extract_data()
    transformed_data(raw_path)