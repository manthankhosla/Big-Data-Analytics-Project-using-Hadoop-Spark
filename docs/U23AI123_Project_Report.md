# Technical Project Report: Bank Profitability Prediction on Distributed Multinode Cluster
**Student / Author ID**: U23AI123  
**Domain**: Big Data Analytics / Distributed Machine Learning  

---

## 1. Executive Summary
Predicting bank profitability (binary outcome: Profit vs. Loss in the subsequent operating year) using current-year financial ratios is a critical decision-support mechanism in quantitative risk management. Processing enterprise-scale financial datasets (4.5 GB, 650,000+ records, 796 raw features) is impossible on single-machine environments due to RAM bottlenecking and serial disk I/O.

This project deploys an end-to-end distributed analytical framework leveraging **Hadoop HDFS**, **Apache YARN**, **Apache Hive**, and **PySpark MLlib**. The resulting weighted Logistic Regression pipeline achieves an **AUC Score of 0.949** and **90.99% accuracy**.

---

## 2. Infrastructure Setup & Architecture
The cluster relies on a Master-Worker node topology:
- **Master Node**: Runs NameNode, ResourceManager, Hive Metastore (MySQL database backend), and Jupyter Server interface.
- **Worker Nodes**: Runs DataNodes and NodeManagers across dedicated virtual nodes.
- **Inter-node Communication**: Configured passwordless SSH authentication across all cluster nodes.

---

## 3. Data Cleaning & Feature Engineering
- **Feature Selection**: Filtered 796 raw financial metrics down to 74 key ratios based on variance thresholds and missing value constraints (cutoff ratio $\le 0.40$).
- **Window Functions**: Computed target label $ROA_{next\_year}$ using `lead("ROA", 1).over(Window.partitionBy("bank_id").orderBy("year"))`.
- **Handling Class Imbalance**: Implemented cost-sensitive learning via custom class weights ($W_{profit} = 0.104$, $W_{loss} = 1.0$) to counteract the heavy 90.6% / 9.4% class skew.

---

## 4. PySpark MLlib Pipeline Implementation
The pipeline combines three core stages:
1. `Imputer`: Fills null value gaps across financial features using mean column statistics.
2. `VectorAssembler`: Packs 74 numeric columns into dense PySpark feature vectors.
3. `Weighted LogisticRegression`: Trains classification model with $L_2$ regularization ($\lambda = 0.01$).

---

## 5. Evaluation & Results
- **Area Under ROC (AUC)**: `0.949`
- **Overall Accuracy**: `90.99%`
- **Saved Artifacts**: Saved trained pipeline model state to HDFS (`/user/hadoop/models/my_bank_model`) and synchronized locally via SCP.
