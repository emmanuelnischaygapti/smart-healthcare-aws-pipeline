"""
AWS Glue ETL Job – Bronze → Silver
Reads raw CSV/JSON from S3 Bronze zone, cleans and normalises the data,
then writes Parquet to the Silver zone partitioned by year/month.

Upload this script to s3://<scripts-bucket>/glue/etl_bronze_to_silver.py
and reference it when creating the Glue Job in the console or via CLI.
"""

import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as F
from pyspark.sql.types import DoubleType, IntegerType, TimestampType

args = getResolvedOptions(
    sys.argv,
    [
        "JOB_NAME",
        "BRONZE_BUCKET",   # e.g. s3://healthcare-datalake/bronze/
        "SILVER_BUCKET",   # e.g. s3://healthcare-datalake/silver/
    ],
)

sc         = SparkContext()
glueContext = GlueContext(sc)
spark      = glueContext.spark_session
job        = Job(glueContext)
job.init(args["JOB_NAME"], args)

BRONZE = args["BRONZE_BUCKET"].rstrip("/")
SILVER = args["SILVER_BUCKET"].rstrip("/")

# ── 1. Patients ───────────────────────────────────────────────────────────────

patients_raw = spark.read.option("header", True).csv(f"{BRONZE}/patients/")

patients = (
    patients_raw
    .withColumn("age",                F.col("age").cast(IntegerType()))
    .withColumn("chronic_conditions", F.col("chronic_conditions").cast(IntegerType()))
    .dropDuplicates(["patient_id"])
    .filter(F.col("patient_id").isNotNull())
)

patients.write.mode("overwrite").parquet(f"{SILVER}/patients/")
print(f"Patients written: {patients.count()} rows")

# ── 2. Admissions ─────────────────────────────────────────────────────────────

admissions_raw = spark.read.option("header", True).csv(f"{BRONZE}/admissions/")

admissions = (
    admissions_raw
    .withColumn("length_of_stay_days",    F.col("length_of_stay_days").cast(IntegerType()))
    .withColumn("readmitted_within_30d",  F.col("readmitted_within_30d").cast(IntegerType()))
    .withColumn("total_cost_usd",         F.col("total_cost_usd").cast(DoubleType()))
    .withColumn("waiting_time_minutes",   F.col("waiting_time_minutes").cast(IntegerType()))
    .withColumn("admit_date",             F.to_date("admit_date", "yyyy-MM-dd"))
    .withColumn("discharge_date",         F.to_date("discharge_date", "yyyy-MM-dd"))
    .withColumn("year",                   F.year("admit_date"))
    .withColumn("month",                  F.month("admit_date"))
    .dropDuplicates(["admission_id"])
    .filter(F.col("admit_date").isNotNull())
)

(
    admissions.write
    .mode("overwrite")
    .partitionBy("year", "month")
    .parquet(f"{SILVER}/admissions/")
)
print(f"Admissions written: {admissions.count()} rows")

# ── 3. IoT Vitals ─────────────────────────────────────────────────────────────

vitals_raw = spark.read.json(f"{BRONZE}/iot_vitals/")

vitals = (
    vitals_raw
    .withColumn("timestamp",         F.to_timestamp("timestamp", "yyyy-MM-dd'T'HH:mm:ss"))
    .withColumn("heart_rate_bpm",    F.col("heart_rate_bpm").cast(DoubleType()))
    .withColumn("spo2_pct",          F.col("spo2_pct").cast(DoubleType()))
    .withColumn("systolic_bp",       F.col("systolic_bp").cast(DoubleType()))
    .withColumn("diastolic_bp",      F.col("diastolic_bp").cast(DoubleType()))
    .withColumn("temperature_c",     F.col("temperature_c").cast(DoubleType()))
    .withColumn("respiratory_rate",  F.col("respiratory_rate").cast(DoubleType()))
    .withColumn("anomaly_flag",      F.col("anomaly_flag").cast(IntegerType()))
    .withColumn("year",              F.year("timestamp"))
    .withColumn("month",             F.month("timestamp"))
    .withColumn("day",               F.dayofmonth("timestamp"))
    .filter(F.col("patient_id").isNotNull())
    .filter((F.col("heart_rate_bpm") > 0) & (F.col("spo2_pct") > 0))
)

(
    vitals.write
    .mode("overwrite")
    .partitionBy("year", "month", "day")
    .parquet(f"{SILVER}/iot_vitals/")
)
print(f"IoT vitals written: {vitals.count()} rows")

job.commit()
print("Bronze → Silver ETL complete.")
