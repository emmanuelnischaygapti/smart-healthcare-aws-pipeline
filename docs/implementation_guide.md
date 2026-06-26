# Implementation Guide
## Smart Healthcare Data Pipeline on AWS

---

## Prerequisites

| Tool | Version | Purpose |
|------|---------|---------|
| AWS CLI | ≥ 2.x | Deploy CloudFormation, upload files |
| Python | ≥ 3.11 | Run data generator and notebook |
| pip packages | — | `pandas matplotlib seaborn scikit-learn boto3` |
| AWS Account | Free Tier | All services |

---

## Step 1 – Generate Synthetic Data

```bash
cd data/
python generate_synthetic_data.py
```

Expected output in `data/sample_data/`:
- `patients.csv` — 500 rows
- `admissions.csv` — 1,200 rows
- `iot_vitals.json` — 5,000 records
- `iot_vitals_ndjson.json` — same data, newline-delimited (Firehose format)

---

## Step 2 – Deploy CloudFormation Stack

### 2a. Create a scripts S3 bucket (manual, one-time)

In AWS Console → S3 → **Create bucket**:
- Name: `healthcare-scripts-<your-account-id>`
- Region: `us-east-1`
- Block all public access: ✅

### 2b. Upload Glue scripts and Lambda ZIPs

```bash
# Zip Lambda functions
cd lambda/data_ingestion && zip -r ../../data_ingestion.zip . && cd ../..
cd lambda/trigger_glue   && zip -r ../../trigger_glue.zip   . && cd ../..

# Upload everything
SCRIPTS_BUCKET="healthcare-scripts-<your-account-id>"

aws s3 cp glue/etl_bronze_to_silver.py s3://$SCRIPTS_BUCKET/glue/
aws s3 cp glue/etl_silver_to_gold.py   s3://$SCRIPTS_BUCKET/glue/
aws s3 cp data_ingestion.zip            s3://$SCRIPTS_BUCKET/lambda/
aws s3 cp trigger_glue.zip             s3://$SCRIPTS_BUCKET/lambda/
```

### 2c. Deploy the CloudFormation stack

```bash
aws cloudformation deploy \
  --template-file cloudformation/infrastructure.yaml \
  --stack-name healthcare-pipeline-dev \
  --parameter-overrides GlueScriptsBucket=$SCRIPTS_BUCKET \
  --capabilities CAPABILITY_NAMED_IAM \
  --region us-east-1
```

Wait ~3 minutes for the stack to reach `CREATE_COMPLETE`.

```bash
# Get the Data Lake bucket name
aws cloudformation describe-stacks \
  --stack-name healthcare-pipeline-dev \
  --query "Stacks[0].Outputs" --output table
```

---

## Step 3 – Upload Raw Data to S3 Bronze Zone

```bash
DATALAKE_BUCKET=$(aws cloudformation describe-stacks \
  --stack-name healthcare-pipeline-dev \
  --query "Stacks[0].Outputs[?OutputKey=='DataLakeBucketName'].OutputValue" \
  --output text)

aws s3 cp data/sample_data/patients.csv    s3://$DATALAKE_BUCKET/bronze/patients/
aws s3 cp data/sample_data/admissions.csv  s3://$DATALAKE_BUCKET/bronze/admissions/
aws s3 cp data/sample_data/iot_vitals.json s3://$DATALAKE_BUCKET/bronze/iot_vitals/
```

Uploading patients.csv automatically triggers the **Ingestion Lambda** (S3 event).

---

## Step 4 – Create Glue ETL Jobs

In AWS Console → **AWS Glue** → **Jobs** → **Create job** → Script editor:

### Job 1: Bronze → Silver

| Setting | Value |
|---------|-------|
| Name | `healthcare-pipeline-bronze-to-silver-dev` |
| IAM Role | `healthcare-pipeline-glue-role-dev` |
| Glue version | Glue 4.0 (Spark 3.3) |
| Script path | `s3://healthcare-scripts-.../glue/etl_bronze_to_silver.py` |
| Job parameters | `--BRONZE_BUCKET s3://<datalake>/bronze` `--SILVER_BUCKET s3://<datalake>/silver` |
| Worker type | G.1X (2 DPU – Free Tier) |

### Job 2: Silver → Gold

| Setting | Value |
|---------|-------|
| Name | `healthcare-pipeline-silver-to-gold-dev` |
| Script path | `s3://healthcare-scripts-.../glue/etl_silver_to_gold.py` |
| Job parameters | `--SILVER_BUCKET s3://<datalake>/silver` `--GOLD_BUCKET s3://<datalake>/gold` |

Run Job 1 first. After it completes successfully, run Job 2.

---

## Step 5 – Run Glue Crawlers

AWS Console → **Glue** → **Crawlers** → select both crawlers → **Run**:

1. `healthcare-pipeline-silver-crawler-dev` → crawls `s3://.../silver/`
2. `healthcare-pipeline-gold-crawler-dev`   → crawls `s3://.../gold/`

This populates the **Glue Data Catalog** (`healthcare_pipeline_db`) with table schemas.

---

## Step 6 – Query with Amazon Athena

1. AWS Console → **Athena** → **Query Editor**
2. Settings → S3 query results location: `s3://<datalake>/athena-results/`
3. Database: `healthcare_pipeline_db`
4. Run queries from `athena/analytics_queries.sql`

**Tip**: Start with Query 1 (readmission rate) to validate the pipeline end-to-end.

---

## Step 7 – Visualize with Amazon QuickSight

1. AWS Console → **QuickSight** → **Sign up** (Standard edition, free 30 days)
2. **Datasets** → **New dataset** → **Athena** → select `healthcare_pipeline_db`
3. Import tables: `department_kpi`, `daily_vitals_agg`, `readmission_risk`
4. Create **Analysis** → add the following visuals:

| Visual | Chart type | Fields |
|--------|-----------|--------|
| Readmission rate by dept | Horizontal bar | department, readmission_rate_pct |
| Monthly admissions trend | Line chart | period, total_admissions |
| IoT anomaly rate | Line chart | date, anomaly_rate_pct |
| Risk distribution | Pie chart | risk_category, count |
| Avg cost by age group | Bar chart | age_group, avg_cost_usd |

5. **Publish dashboard** → share link.

---

## Step 8 – Set Up Kinesis Real-Time Streaming (IoT path)

1. The Firehose delivery stream `healthcare-pipeline-delivery-stream-dev` is already created by CloudFormation.
2. To simulate live IoT data:

```python
import boto3, json, time, random
from datetime import datetime

client = boto3.client('firehose', region_name='us-east-1')
STREAM = 'healthcare-pipeline-delivery-stream-dev'

for i in range(100):
    record = {
        "reading_id": f"LIVE{i:05d}",
        "patient_id": f"P{random.randint(1,500):05d}",
        "timestamp": datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%S"),
        "device_id": f"DEV{random.randint(1,50):03d}",
        "heart_rate_bpm": round(random.gauss(75, 18), 1),
        "spo2_pct": round(min(100, random.gauss(97, 2)), 1),
        "anomaly_flag": 0
    }
    client.put_record(DeliveryStreamName=STREAM,
                      Record={"Data": (json.dumps(record) + "\n").encode()})
    time.sleep(0.1)
print("Done – check S3 Bronze after ~5 min buffer flush")
```

---

## Step 9 – Run the Jupyter Demo Notebook

```bash
pip install pandas matplotlib seaborn scikit-learn jupyter
cd notebooks/
jupyter notebook healthcare_analytics_demo.ipynb
```

Run all cells (Cell → Run All). Charts are saved as PNG files in the notebook directory.

---

## Step 10 – Automate with CloudWatch Events

The CloudFormation stack already creates a **CloudWatch Events Rule** that fires at 07:00 UTC daily. It invokes the **Glue Trigger Lambda**, which runs both Glue jobs in sequence.

To test manually:
```bash
aws lambda invoke \
  --function-name healthcare-pipeline-glue-trigger-dev \
  --payload '{}' \
  response.json && cat response.json
```

---

## Resource Limits Check (Free Tier)

| Resource | Limit | Usage |
|----------|-------|-------|
| S3 buckets | 1 | 1 (with prefixes) ✅ |
| Glue Jobs | 2 | 2 ✅ |
| Athena queries | 1 TB/month | < 1 MB ✅ |
| Lambda invocations | 1M/month | < 100 ✅ |
| Kinesis Firehose | 500 MB/month | < 50 MB ✅ |

---

## Teardown

```bash
# Delete stack (removes all resources)
aws cloudformation delete-stack --stack-name healthcare-pipeline-dev

# Empty and delete the Data Lake bucket manually (S3 buckets with data can't be auto-deleted)
aws s3 rm s3://$DATALAKE_BUCKET --recursive
aws s3 rb s3://$DATALAKE_BUCKET
```
