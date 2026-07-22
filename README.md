# Bank Profitability Prediction on Distributed Multinode Cluster

[![PySpark](https://img.shields.io/badge/PySpark-2.4.8%2B-orange.svg)](https://spark.apache.org/)
[![Hadoop](https://img.shields.io/badge/Hadoop-2.7%2B-yellow.svg)](https://hadoop.apache.org/)
[![Hive](https://img.shields.io/badge/Apache%20Hive-Enabled-blue.svg)](https://hive.apache.org/)
[![AUC](https://img.shields.io/badge/AUC-0.949-brightgreen.svg)]()

A complete end-to-end big data analytics project that predicts bank profitability using a distributed Hadoop-Spark cluster. This project demonstrates enterprise-scale data processing, featuring a 4.5 GB dataset with 650,000+ records processed across multiple nodes.

---

## 🎯 Project Overview
This project tackles the challenge of predicting a bank's future profitability (profit or loss in the next year) based on current-year financial ratios. The dataset's massive scale (4.5 GB, 650,000+ records, 796 features) makes traditional single-machine processing impossible, necessitating a distributed computing approach.

### Key Achievement
- **AUC Score: 0.949** — Demonstrating excellent model performance in distinguishing between profitable and loss-making banks, even with highly imbalanced data (90.6% / 9.4% split).
- **Accuracy: 90.99%**

---

## 🏗️ Architecture & Tech Stack

```mermaid
flowchart TD
    A[4.5 GB Raw CSV Data] -->|HDFS Ingestion| B[(HDFS Distributed Storage)]
    B -->|Hive Metastore| C[Apache Hive]
    C -->|PySpark Dataframe| D[PySpark Data Cleaning & Feature Selection]
    D -->|Window Functions| E[ROA Lead Target Engineering]
    E -->|PySpark MLlib Pipeline| F[Imputer + VectorAssembler + LogisticRegression]
    F -->|Evaluation| G[AUC 0.949 / Accuracy 90.99%]
```

- **Cluster Infrastructure**: Hadoop Multi-Node Cluster (HDFS, YARN)
- **Data Processing**: Apache Spark with PySpark & Spark MLlib
- **Data Warehousing**: Apache Hive with MySQL metastore
- **Development Environment**: Jupyter Notebook on Master Node

---

## 🚀 Directory Structure
```text
├── config/                  # SparkSession factory & hyperparameter configs
├── data/                    # Local sample dataset folder
├── docs/                    # Environment setup guide & Technical report
├── my_bank_model_local/     # Trained PySpark MLlib pipeline artifacts
├── notebooks/               # Jupyter notebooks for EDA and model training
├── scripts/                 # HDFS, Hive DDL, and backup automation scripts
├── src/                     # Modular Python code (data generator, cleaning, ML pipeline)
└── tests/                   # Test suite for data & ML modules
```

---

## 🛠️ Quick Start & Execution

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
2. **Generate Synthetic Sample Dataset**:
   ```bash
   python src/data_generator.py
   ```
3. **Run Test Suite**:
   ```bash
   python -m unittest tests/test_data_generator.py
   ```
4. **Execute PySpark Session**:
   ```bash
   python config/spark_hive_config.py
   ```

---

## 📈 Detailed Reports
- See [Docs Environment Setup Guide](docs/setup_guide.md)
- See [Project Report](docs/U23AI123_Project_Report.md)
