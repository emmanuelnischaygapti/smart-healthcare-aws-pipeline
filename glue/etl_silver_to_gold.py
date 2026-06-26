"""
AWS Glue ETL Job – Silver → Gold
Joins Silver-zone Parquet tables, computes aggregated analytics metrics,
and writes curated Gold-zone tables for Athena / QuickSight consumption.
"""

import sys
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql import functions as F, Window

args = getResolvedOptions(
    sys.argv,
    ["JOB_NAME", "SILVER_BUCKET", "GOLD_BUCKET"],
)

sc          = SparkContext()
glueContext = GlueContext(sc)
spark       = glueContext.spark_session
job         = Job(glueContext)
job.init(args["JOB_NAME"], args)

SILVER = args["SILVER_BUCKET"].rstrip("/")
GOLD   = args["GOLD_BUCKET"].rstrip("/")

# ── Load Silver tables ────────────────────────────────────────────────────────

patients   = spark.read.parquet(f"{SILVER}/patients/")
admissions = spark.read.parquet(f"{SILVER}/admissions/")
vitals     = spark.read.parquet(f"{SILVER}/iot_vitals/")

# ── Gold 1: Patient Admission Summary ────────────────────────────────────────
# Enriched admission records joined with patient demographics.

admission_enriched = (
    admissions
    .join(patients.select("patient_id", "age", "gender", "chronic_conditions", "region"), "patient_id", "left")
    .withColumn("age_group",
        F.when(F.col("age") < 18, "Pediatric")
         .when(F.col("age") < 40, "Young Adult")
         .when(F.col("age") < 65, "Adult")
         .otherwise("Senior"))
)

(
    admission_enriched.write
    .mode("overwrite")
    .partitionBy("year", "month")
    .parquet(f"{GOLD}/admission_enriched/")
)
print(f"Gold admission_enriched: {admission_enriched.count()} rows")

# ── Gold 2: Department KPIs ────────────────────────────────────────────────────

dept_kpi = (
    admissions.groupBy("department", "year", "month")
    .agg(
        F.count("admission_id").alias("total_admissions"),
        F.avg("length_of_stay_days").alias("avg_los_days"),
        F.avg("waiting_time_minutes").alias("avg_wait_minutes"),
        F.avg("total_cost_usd").alias("avg_cost_usd"),
        F.sum("readmitted_within_30d").alias("readmissions"),
        F.round(
            F.sum("readmitted_within_30d") / F.count("admission_id") * 100, 2
        ).alias("readmission_rate_pct"),
        F.countDistinct("patient_id").alias("unique_patients"),
    )
    .orderBy("year", "month", "department")
)

dept_kpi.write.mode("overwrite").parquet(f"{GOLD}/department_kpi/")
print(f"Gold department_kpi: {dept_kpi.count()} rows")

# ── Gold 3: Daily Vital Signs Aggregates ──────────────────────────────────────

daily_vitals = (
    vitals.groupBy("year", "month", "day")
    .agg(
        F.count("reading_id").alias("total_readings"),
        F.avg("heart_rate_bpm").alias("avg_heart_rate"),
        F.avg("spo2_pct").alias("avg_spo2"),
        F.avg("systolic_bp").alias("avg_systolic_bp"),
        F.avg("temperature_c").alias("avg_temperature_c"),
        F.sum("anomaly_flag").alias("total_anomalies"),
        F.round(
            F.sum("anomaly_flag") / F.count("reading_id") * 100, 2
        ).alias("anomaly_rate_pct"),
        F.countDistinct("patient_id").alias("monitored_patients"),
        F.countDistinct("device_id").alias("active_devices"),
    )
    .orderBy("year", "month", "day")
)

daily_vitals.write.mode("overwrite").parquet(f"{GOLD}/daily_vitals_agg/")
print(f"Gold daily_vitals_agg: {daily_vitals.count()} rows")

# ── Gold 4: Readmission Risk Scoring (simple heuristic) ───────────────────────

risk = (
    admission_enriched
    .withColumn("risk_score",
        F.col("chronic_conditions") * 15
        + F.when(F.col("age") >= 65, 20).otherwise(0)
        + F.when(F.col("readmitted_within_30d") == 1, 30).otherwise(0)
        + F.when(F.col("length_of_stay_days") > 7, 10).otherwise(0)
        + F.when(F.col("admission_type") == "Emergency", 10).otherwise(0)
    )
    .withColumn("risk_category",
        F.when(F.col("risk_score") >= 60, "High")
         .when(F.col("risk_score") >= 30, "Medium")
         .otherwise("Low"))
    .select(
        "admission_id", "patient_id", "department", "diagnosis",
        "admit_date", "age", "age_group", "gender", "chronic_conditions",
        "risk_score", "risk_category", "readmitted_within_30d"
    )
)

risk.write.mode("overwrite").parquet(f"{GOLD}/readmission_risk/")
print(f"Gold readmission_risk: {risk.count()} rows")

job.commit()
print("Silver → Gold ETL complete.")
