"""
Synthetic Bank Financial Data Generator module.
Generates realistic financial ratio samples for local testing.
"""

import pandas as pd
import numpy as np
import os


def generate_synthetic_bank_data(num_records=1000, num_features=74, output_path="data/sample_bank_data.csv"):
    """
    Generates synthetic bank financial ratio dataset.
    """
    np.random.seed(42)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    bank_ids = [f"BANK_{i:06d}" for i in range(1, num_records + 1)]
    years = np.random.choice([2020, 2021, 2022], size=num_records)

    feature_data = np.random.normal(loc=0.05, scale=0.15, size=(num_records, num_features))
    feature_cols = [f"ratio_{i:02d}" for i in range(1, num_features + 1)]

    df = pd.DataFrame(feature_data, columns=feature_cols)
    df.insert(0, "year", years)
    df.insert(0, "bank_id", bank_ids)

    # Key metrics
    df["ROA"] = np.random.normal(loc=0.015, scale=0.03, size=num_records)
    df["ROE"] = df["ROA"] * np.random.uniform(5, 12, size=num_records)

    df.to_csv(output_path, index=False)
    print(f"Generated synthetic bank dataset: {output_path} with shape {df.shape}")
    return output_path


if __name__ == "__main__":
    generate_synthetic_bank_data()
