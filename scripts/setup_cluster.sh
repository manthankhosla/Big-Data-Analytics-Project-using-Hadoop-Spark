#!/bin/bash
# HDFS Cluster Environment Preparation Script

echo "=== Initializing HDFS Cluster Directory Structure ==="

# Create directories in HDFS
hdfs dfs -mkdir -p /user/hadoop/bank_data
hdfs dfs -mkdir -p /user/hadoop/models
hdfs dfs -mkdir -p /user/hadoop/hive/warehouse

# Set permissions
hdfs dfs -chmod -R 777 /user/hadoop

echo "=== Uploading Data to HDFS ==="
# hdfs dfs -put data/bank_dataset.csv /user/hadoop/bank_data/

echo "HDFS environment setup complete."
