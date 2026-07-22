-- Hive Data Warehousing Table Schema DDL
CREATE DATABASE IF NOT EXISTS bank_analytics;
USE bank_analytics;

CREATE EXTERNAL TABLE IF NOT EXISTS bank_financials_raw (
    bank_id STRING,
    year INT,
    ROA FLOAT,
    ROE FLOAT,
    net_income DOUBLE,
    total_assets DOUBLE,
    total_liabilities DOUBLE,
    tier1_capital_ratio FLOAT,
    leverage_ratio FLOAT,
    non_performing_loans DOUBLE
)
ROW FORMAT DELIMITED
FIELDS TERMINATED BY ','
STORED AS TEXTFILE
LOCATION '/user/hadoop/bank_data/';
