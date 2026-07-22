"""
Utility functions for model persistence and metrics evaluation.
"""

import os
from pyspark.ml.evaluation import BinaryClassificationEvaluator


def evaluate_model(predictions, label_col="label"):
    """
    Evaluates predictions dataframe using Area Under ROC metric.
    """
    evaluator = BinaryClassificationEvaluator(
        rawPredictionCol="rawPrediction",
        labelCol=label_col,
        metricName="areaUnderROC"
    )
    auc = evaluator.evaluate(predictions)
    return auc


def save_pipeline_model(model, path="my_bank_model_local"):
    """
    Saves trained pipeline model to disk.
    """
    os.makedirs(path, exist_ok=True)
    model.write().overwrite().save(path)
    print(f"Model successfully saved to {path}")
