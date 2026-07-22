"""
Data Cleaning & Preprocessing Module.
Handles missing values, outlier detection, and column filtering.
"""

from pyspark.sql.functions import col, count, when, isnan


def analyze_missing_values(df):
    """
    Computes count of null/NaN values per column.
    """
    null_counts = df.select([
        count(when(col(c).isNull() | isnan(c), c)).alias(c)
        for c in df.columns if c not in ["bank_id", "year"]
    ])
    return null_counts


def filter_high_missing_columns(df, threshold=0.40):
    """
    Drops columns exceeding missing value threshold ratio.
    """
    total_rows = df.count()
    null_counts = analyze_missing_values(df).collect()[0].asDict()

    cols_to_keep = [
        c for c, null_cnt in null_counts.items()
        if (null_cnt / total_rows) <= threshold
    ]
    cols_to_keep = ["bank_id", "year"] + cols_to_keep
    return df.select([col(c) for c in cols_to_keep])
