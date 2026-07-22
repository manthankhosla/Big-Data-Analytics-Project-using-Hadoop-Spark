"""
Feature Engineering Module.
Computes target variables using Spark Window Functions and handles class weighting.
"""

from pyspark.sql import Window
from pyspark.sql.functions import col, lead, when


def create_target_variable(df):
    """
    Creates target variable ROA_next_year using window functions.
    Classifies profitability label: 1 if ROA_next_year > 0 else 0.
    """
    window_spec = Window.partitionBy("bank_id").orderBy("year")

    df_target = df.withColumn("ROA_next_year", lead("ROA", 1).over(window_spec))
    df_labelled = df_target.filter(col("ROA_next_year").isNotNull()) \
                           .withColumn("label", when(col("ROA_next_year") > 0, 1.0).otherwise(0.0))
    return df_labelled


def apply_class_weights(df, profit_weight=0.104, loss_weight=1.0):
    """
    Adds class weight column for handling dataset imbalance.
    """
    df_weighted = df.withColumn(
        "weight",
        when(col("label") == 1.0, profit_weight).otherwise(loss_weight)
    )
    return df_weighted
