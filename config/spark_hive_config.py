"""
SparkSession Factory Module
Configures PySpark session with Hive metastore support and local/cluster execution parameters.
"""

import sys
import os

try:
    from pyspark.sql import SparkSession
except ImportError:
    import findspark
    findspark.init()
    from pyspark.sql import SparkSession


from src.logger import setup_logger

logger = setup_logger("SparkConfig")


def get_spark_session(app_name="BankProfitabilityPrediction", enable_hive=True):
    """
    Builds and returns a PySpark SparkSession.
    """
    logger.info(f"Building SparkSession for app: {app_name} (Hive enabled: {enable_hive})")
    builder = SparkSession.builder \
        .appName(app_name) \
        .config("spark.serializer", "org.apache.spark.serializer.KryoSerializer") \
        .config("spark.sql.shuffle.partitions", "200") \
        .config("spark.driver.memory", "4g")

    if enable_hive:
        builder = builder.enableHiveSupport()

    spark = builder.getOrCreate()
    logger.info(f"SparkSession successfully initialized. PySpark Version: {spark.version}")
    return spark


if __name__ == "__main__":
    spark = get_spark_session(enable_hive=False)
    print(f"Spark Session initialized: {spark.version}")
    spark.stop()
