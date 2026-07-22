"""
PySpark MLlib Pipeline Construction Module.
Builds Imputer, VectorAssembler, and Logistic Regression stages.
"""

from pyspark.ml import Pipeline
from pyspark.ml.feature import Imputer, VectorAssembler
from pyspark.ml.classification import LogisticRegression


def build_mllib_pipeline(feature_cols, label_col="label", weight_col="weight"):
    """
    Constructs PySpark MLlib Pipeline.
    """
    imputed_cols = [f"{c}_imputed" for c in feature_cols]

    imputer = Imputer(inputCols=feature_cols, outputCols=imputed_cols).setStrategy("mean")

    assembler = VectorAssembler(inputCols=imputed_cols, outputCol="features")

    lr = LogisticRegression(
        featuresCol="features",
        labelCol=label_col,
        weightCol=weight_col,
        maxIter=100,
        regParam=0.01
    )

    pipeline = Pipeline(stages=[imputer, assembler, lr])
    return pipeline
