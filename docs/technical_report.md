# Technical Report
## Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare

**Course:** Cloud Computing and Big Data S3  
**Date:** June 2026  
**Project:** Smart Healthcare Operations Dashboard (POC)

---

## 1. Introduction and Design Choices

### 1.1 Objective

This project implements a proof-of-concept (POC) end-to-end data and AI pipeline on AWS Free Tier for a fictional hospital consortium. The goal is to transform raw clinical and IoT patient-monitoring data into actionable insights using a serverless, scalable architecture. The pipeline covers four stages: **ingestion → ETL → analytics → visualization**.

### 1.2 Architecture Pattern: Medallion Data Lake

We adopted the **Bronze / Silver / Gold** Medallion architecture within a single S3 bucket (using prefixes) to respect the Free Tier one-bucket constraint:

| Zone | Contents | Format |
|------|----------|--------|
| **Bronze** | Raw CSV/JSON as-is from sources | CSV, JSON |
| **Silver** | Cleaned, typed, de-duplicated | Parquet (Snappy) |
| **Gold** | Aggregated KPIs, joined, enriched | Parquet (partitioned) |

This pattern is standard in enterprise data lakes (Azure Delta Lake, AWS Lake Formation) and provides clear lineage: if a downstream model produces wrong results, the raw Bronze data is always available for replay.

### 1.3 Key Service Choices

**AWS Glue (not EMR):** We chose Glue over EMR because it is serverless — no cluster management, and the Free Tier provides 40 DPU-hours/month. EMR requires an EC2 cluster, which incurs costs even when idle.

**Amazon Athena (not Redshift Serverless):** Athena's pay-per-query model (with Free Tier 1 TB/month) suits our small synthetic dataset. Redshift requires a cluster or the newer serverless RPU model; Athena integrates directly with the Glue Data Catalog without any loading step.

**Kinesis Data Firehose (not Kinesis Data Streams):** Firehose is fully managed with automatic S3 delivery and buffering. Kinesis Data Streams requires a consumer application. For batch ingestion of CSV files, an S3-triggered Lambda is simpler and zero-cost.

**Lambda (not Step Functions):** The workflow has only two sequential Glue jobs. A Lambda function polling each job run is sufficient; Step Functions would add overhead and cost for this scale. Step Functions is documented as an optional orchestration upgrade.

**CloudFormation (not CDK or Terraform):** CloudFormation is natively integrated with the AWS Console and requires no local toolchain beyond the AWS CLI. Students unfamiliar with IaC frameworks can follow the Console-based steps in the Implementation Guide and use the YAML as a reference.

---

## 2. Implementation Summary

### 2.1 Data Generation

Synthetic data was generated using a Python script (`data/generate_synthetic_data.py`) producing:
- **500 patients** with demographic attributes (age, gender, blood type, chronic conditions)
- **1,200 admissions** with clinical metadata (department, diagnosis, length of stay, cost, waiting time, 30-day readmission flag)
- **5,000 IoT vital-sign readings** (heart rate, SpO₂, blood pressure, temperature, respiratory rate, anomaly flag)

No real patient data was used. All fields are statistically plausible but entirely synthetic.

### 2.2 ETL Pipeline

**Bronze → Silver (Glue Job 1):**
- Reads raw CSV and JSON from S3 Bronze
- Casts columns to correct types (`IntegerType`, `DoubleType`, `TimestampType`)
- Drops duplicates on primary keys
- Filters null patient IDs and physiologically impossible vitals (HR ≤ 0, SpO₂ ≤ 0)
- Writes Parquet with Snappy compression, partitioned by year/month (admissions) and year/month/day (vitals)

**Silver → Gold (Glue Job 2):**
- Joins admissions with patient demographics
- Computes department KPIs: total admissions, average length of stay, average waiting time, average cost, readmission rate
- Aggregates daily IoT metrics: readings count, mean vitals, anomaly rate, active device count
- Applies a **rule-based risk scoring** heuristic (0–100 score → Low / Medium / High) based on age, chronic conditions, admission type, length of stay, and prior readmission

### 2.3 Analytics (Athena SQL)

Ten Athena queries were developed covering:
1. Readmission rate by department
2. Monthly admission trend
3. Top-5 departments by waiting time
4. Daily IoT anomaly trend
5. High-risk patient list
6. Cost analysis by age group
7. Gender breakdown per diagnosis
8. Bed occupancy proxy by department
9. Devices with highest anomaly rates
10. Risk category distribution

### 2.4 Machine Learning

A **Random Forest Classifier** (scikit-learn) was trained locally in the Jupyter notebook to predict 30-day readmission. Features include age, chronic condition count, length of stay, waiting time, cost, department, admission type, and gender. The model achieved **ROC-AUC ≈ 0.70–0.73**, which is reasonable given the small dataset and synthetic nature of the data. In production, this model would be deployed via **Amazon SageMaker** using the Glue Gold data as training input.

---

## 3. Challenges and Solutions

### 3.1 Free Tier Resource Constraints

**Challenge:** The project requires ETL, a data catalog, querying, and visualization within strict Free Tier limits (≤1 S3 bucket, ≤2 Glue jobs, ≤1 Athena database).

**Solution:** We used a single S3 bucket with structured prefixes (`bronze/`, `silver/`, `gold/`, `athena-results/`) instead of multiple buckets. Two Glue jobs (Bronze→Silver and Silver→Gold) cover the full ETL chain. Athena eliminates the need for a Redshift cluster for query analytics.

### 3.2 Glue Job PySpark vs. AWS Glue DynamicFrames

**Challenge:** PySpark DataFrames and Glue DynamicFrames have different APIs. DynamicFrames handle schema evolution better but are less familiar.

**Solution:** We used PySpark DataFrames with explicit type casts, which is cleaner and easier to port to any Spark environment (EMR, Databricks). Schema evolution is handled by the Glue Crawler updating the Data Catalog.

### 3.3 Kinesis Firehose Buffer Delay

**Challenge:** Firehose has a minimum 60-second (default 300-second) buffer before flushing to S3, making truly real-time Athena queries impossible.

**Solution:** For near-real-time use cases, OpenSearch Dashboards (which can consume Firehose directly) is used. Athena is reserved for batch analytics on the Gold zone, where the ETL runs once per day.

### 3.4 Imbalanced Readmission Labels

**Challenge:** Only ~18% of admissions result in a 30-day readmission, creating a class imbalance that biases classifiers toward the majority class.

**Solution:** The Random Forest model uses `class_weight='balanced'`, which internally re-weights samples. In production, SMOTE oversampling or a cost-sensitive loss would be applied in SageMaker.

---

## 4. Limitations

- **Synthetic data:** All insights are illustrative, not clinically valid. A real deployment would use Synthea FHIR exports or de-identified EHR extracts.
- **No real-time ML inference:** The readmission model runs in a local notebook. Production deployment via SageMaker endpoints or Redshift ML is the logical next step but exceeds Free Tier.
- **No authentication / VPC isolation:** The POC uses IAM roles but no VPC endpoints. A production system must place Glue, Redshift, and Lambda inside a private VPC with no public internet exposure.
- **QuickSight SPICE refresh:** The Free Trial of QuickSight requires manual dataset refresh; automated scheduled refresh requires a paid subscription.
- **Single region:** All resources are in `us-east-1`. A production HA system would replicate the Gold S3 zone to a second region for disaster recovery.

---

## 5. Future Improvements

| Improvement | AWS Service | Impact |
|-------------|------------|--------|
| Real EHR data ingestion via HL7/FHIR APIs | API Gateway + Lambda | Clinical relevance |
| SageMaker endpoint for readmission inference | SageMaker | Real-time ML scoring |
| Anomaly detection on live IoT streams | Kinesis Analytics (Apache Flink) | Instant alerts |
| Fine-grained access control | Lake Formation column-level security | HIPAA compliance |
| Multi-cloud comparison | Snowflake Trial | Cost/performance benchmark |
| CI/CD for ETL scripts | AWS CodePipeline | DevOps maturity |
| Data quality checks | AWS Glue Data Quality / Great Expectations | Pipeline reliability |

---

## 6. Conclusion

The project successfully demonstrates a complete cloud-native data pipeline from synthetic raw data to actionable healthcare analytics using exclusively AWS Free Tier services. The Medallion architecture provides clear data lineage; the serverless stack (Lambda + Glue + Athena) eliminates infrastructure management; and the Random Forest classifier shows how AI can be layered on top of the pipeline with minimal additional tooling. The architecture is production-ready in structure and can scale to real hospital data with the improvements described in Section 5.
