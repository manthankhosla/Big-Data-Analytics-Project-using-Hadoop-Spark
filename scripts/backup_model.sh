#!/bin/bash
# Backup Trained PySpark Model via SCP simulation script

REMOTE_USER="hadoop"
REMOTE_HOST="master-node.cluster.local"
REMOTE_PATH="/user/hadoop/models/my_bank_model"
LOCAL_PATH="./my_bank_model_local"

echo "=== Initiating Model Backup from Cluster ==="
echo "Copying trained PySpark pipeline from ${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_PATH} to ${LOCAL_PATH}..."

# scp -r ${REMOTE_USER}@${REMOTE_HOST}:${REMOTE_PATH} ${LOCAL_PATH}

echo "Model backup complete."
