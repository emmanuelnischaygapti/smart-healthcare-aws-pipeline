# Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare

> **EPITA S3 Final Project — Cloud Computing & Big Data | 2026**

![AWS](https://img.shields.io/badge/AWS-Cloud-orange?logo=amazon-aws&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)
![PySpark](https://img.shields.io/badge/PySpark-ETL-red?logo=apache-spark&logoColor=white)
![ML](https://img.shields.io/badge/ML-Random%20Forest-green?logo=scikit-learn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-lightgrey)

---

## Project Overview

A fully automated, serverless, end-to-end healthcare data analytics pipeline built entirely on **AWS Free Tier**. The system ingests raw hospital data, transforms it through a **Medallion Architecture** (Bronze → Silver → Gold), runs analytics with **Amazon Athena**, visualises insights on an **Amazon QuickSight** live dashboard, and predicts 30-day patient readmission risk using a **Random Forest ML model on Amazon SageMaker**.

### The Problem
Hospitals generate enormous amounts of data every day — patient admissions, IoT vital sign readings, lab results, billing records. But this data sits in disconnected systems with no unified view. By the time someone manually analyses it, it is too late to act on it clinically.

### Our Solution
A cloud-native pipeline that:
- **Collects** batch and real-time streaming hospital data automatically
- **Cleans and transforms** it using serverless PySpark ETL jobs
- **Analyses** it using SQL with no database server
- **Visualises** it on a live interactive dashboard
- **Predicts** which patients are at risk of readmission using AI

---

## Group Members

| # | Name | Role |
|---|------|------|
| 1 | Gopichandu Pallapu | Introduction & Problem Statement |
| 2 | Rishi Varma Budime | Architecture & AWS Services |
| 3 | Manikanta Amareswarapu | Data Pipeline & ETL |
| 4 | Emmanuel Nischay Gapti | Dashboard & Athena Analytics |
| 5 | Trinath Gurrapusala | ML Model, Results & Conclusion |

---

## Architecture

```
Synthetic Data (500 patients | 1,200 admissions | 5,000 IoT readings)
        │
        ├──── Batch CSV ──────► AWS Lambda (Ingestion) ──────────────────┐
        │                                                                 │
        └──── IoT Stream ─────► Amazon Kinesis Data Firehose ────────────┤
                                                                          ▼
                                                                   S3 — BRONZE
                                                                  (Raw CSV/JSON)
                                                                          │
                                              CloudWatch Events (07:00 UTC daily)
                                                         │
                                                         ▼
                                               AWS Lambda (Trigger)
                                                         │
                                                         ▼
                                              AWS Glue Job 1 (PySpark)
                                              Bronze → Silver ETL
                                              (Clean, Deduplicate, Parquet)
                                                         │
                                                         ▼
                                                  S3 — SILVER
                                                (Clean Parquet)
                                                         │
                                                         ▼
                                              AWS Glue Job 2 (PySpark)
                                              Silver → Gold ETL
                                              (Aggregate, Join, KPIs)
                                                         │
                                                         ▼
                                                   S3 — GOLD
                                             (Analytics-ready Parquet)
                                                         │
                                          ┌──────────────┼──────────────┐
                                          ▼              ▼              ▼
                                   Amazon Athena   Amazon QuickSight  Amazon SageMaker
                                   (SQL Queries)   (8 Live Charts)    (Random Forest ML)
                                                                       ROC-AUC = 0.737
```

**Glue Crawlers** scan Silver and Gold zones → register schemas in **Glue Data Catalog** → enables Athena SQL queries.

---

## Key Results

| Metric | Value |
|--------|-------|
| Patients processed | 500 |
| Admissions analysed | 1,200 |
| IoT readings processed | 5,000 |
| Overall readmission rate | 11.1% |
| High-risk patients flagged | 36.2% |
| IoT anomaly rate detected | 5.3% |
| ML model ROC-AUC score | **0.737** |
| Top readmission predictor | Chronic conditions (45%) |
| Total AWS infrastructure cost | ~$0.00 (Free Tier) |

---

## AWS Services Used

| Service | Purpose |
|---------|---------|
| **Amazon S3** | Data lake — Bronze, Silver, Gold zones |
| **AWS Lambda** | Ingestion trigger + Glue pipeline orchestrator |
| **Amazon Kinesis Firehose** | Real-time IoT streaming to S3 |
| **AWS Glue (PySpark)** | ETL Job 1 (Bronze→Silver) + Job 2 (Silver→Gold) |
| **AWS Glue Crawlers** | Auto schema discovery |
| **AWS Glue Data Catalog** | Central metadata registry |
| **Amazon Athena** | Serverless SQL analytics on S3 |
| **Amazon QuickSight** | Interactive live dashboard (8 charts) |
| **Amazon SageMaker** | ML model training and evaluation |
| **Amazon CloudWatch** | Daily pipeline scheduling + monitoring |
| **AWS IAM** | Roles and permissions |

---

## Project Structure

```
smart-healthcare-aws-pipeline/
├── data/
│   ├── generate_synthetic_data.py      # Generates 500 patients, 1,200 admissions, 5,000 IoT readings
│   └── sample_data/                    # CSV and JSON output files
│       ├── patients.csv
│       ├── admissions.csv
│       └── iot_vitals.json
├── lambda/
│   ├── data_ingestion/
│   │   └── lambda_function.py          # S3 event trigger → Bronze ingestion
│   └── trigger_glue/
│       └── lambda_function.py          # CloudWatch → Glue Job orchestrator
├── glue/
│   ├── etl_bronze_to_silver.py         # PySpark: clean, deduplicate, Parquet
│   └── etl_silver_to_gold.py           # PySpark: aggregate, join, KPI calculation
├── athena/
│   └── analytics_queries.sql           # 10 SQL analytics queries
├── notebooks/
│   ├── healthcare_analytics_demo.ipynb # Full pipeline demo notebook
│   └── dashboard_output/               # Generated chart PNGs
├── cloudformation/
│   └── infrastructure.yaml             # Full AWS stack as Infrastructure as Code
└── docs/
    ├── architecture_drawio.xml         # draw.io architecture diagram (AWS icons)
    ├── architecture_diagram.png        # Architecture diagram PNG
    ├── implementation_guide.md         # Step-by-step AWS deployment guide
    └── technical_report.md             # Design decisions and technical report
```

---

## QuickSight Dashboard — 8 Charts

| Sheet | Chart | Insight |
|-------|-------|---------|
| 1 | Readmission Rate by Department | Oncology highest at 13% |
| 2 | Monthly Admission Trend | Volume by department |
| 4 | Readmitted vs Non-Readmitted | 11.1% overall readmission rate |
| 5 | Average Cost by Department | Neurology & Cardiology highest ~$46K |
| 5 | Average Length of Stay | Consistent ~11 days across departments |
| 6 | Cost vs Length of Stay | Scatter — no strong linear correlation |
| 8 | Admissions by Type | Equal split: Emergency, Elective, Urgent |
| 9 | Total Bed Days by Department | Emergency leads at 2.5K bed days |

---

## Machine Learning — SageMaker

- **Algorithm:** Random Forest Classifier (scikit-learn)
- **Task:** Predict 30-day patient readmission (binary classification)
- **Instance:** ml.t2.medium (AWS Free Tier)
- **Features:** Age, chronic conditions, length of stay, waiting time, cost, department, admission type, gender
- **Train/Test Split:** 80% / 20% on 1,200 records
- **Result: ROC-AUC = 0.737**
- **Top predictor:** Number of chronic conditions (~45% feature importance)

---

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/emmanuelnischaygapti/smart-healthcare-aws-pipeline.git
cd smart-healthcare-aws-pipeline

# 2. Install dependencies
pip install pandas matplotlib seaborn scikit-learn boto3 jupyter

# 3. Generate synthetic data
python data/generate_synthetic_data.py

# 4. Run the demo notebook
jupyter notebook notebooks/healthcare_analytics_demo.ipynb
```

---

## AWS Deployment

The entire infrastructure is defined as code in `cloudformation/infrastructure.yaml`.

For step-by-step deployment instructions see `docs/implementation_guide.md`.

---

## Evaluation Criteria Coverage

| Criterion | Weight | Covered By |
|-----------|--------|-----------|
| Technical Design & Architecture | 30% | `docs/architecture_drawio.xml`, Medallion Architecture, IaC |
| Implementation & AWS Usage | 30% | `glue/`, `lambda/`, `cloudformation/`, live AWS deployment |
| Analytics & AI | 20% | `athena/analytics_queries.sql`, SageMaker Random Forest ROC-AUC 0.737 |
| Documentation & Dashboard | 15% | `docs/`, QuickSight 8 charts, this README |
| Originality | 5% | Medallion architecture + risk scoring + IoT anomaly detection |

---

## Data Privacy Note

All data used in this project is **synthetically generated** and does not contain any real patient information. Synthetic data was chosen to comply with GDPR and HIPAA regulations while still producing statistically meaningful healthcare analytics patterns.

---

*Built with AWS Free Tier — Total infrastructure cost: ~$0.00*
