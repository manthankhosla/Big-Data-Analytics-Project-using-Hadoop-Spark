# Environment and Infrastructure Setup Guide

## System Requirements
- Ubuntu 20.04 / 22.04 LTS (Multi-node setup) or Windows 10/11 with WSL2 / PySpark environment
- Java OpenJDK 8 or 11
- Hadoop 2.7+ / 3.x multinode cluster
- Apache Spark 2.4.8+ / 3.x with PySpark
- Hive Metastore with MySQL database backend

## Installation Steps
1. Install Java and set `JAVA_HOME`.
2. Configure SSH passwordless login across master and worker nodes.
3. Install Hadoop HDFS & YARN services.
4. Install Spark and place `hive-site.xml` and `mysql-connector-java.jar` in `$SPARK_HOME/conf` and `$SPARK_HOME/jars`.
5. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```
