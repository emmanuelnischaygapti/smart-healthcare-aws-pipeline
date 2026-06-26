-- ============================================================
-- Smart Healthcare Pipeline – Athena Analytics Queries
-- Database: healthcare_db   (created by Glue Crawler)
-- All queries target Gold-zone Parquet tables.
-- ============================================================

-- ── 0. One-time setup ────────────────────────────────────────────────────────
-- Run once in Athena to point to the S3 Gold zone:

CREATE DATABASE IF NOT EXISTS healthcare_db;

-- Athena tables are created automatically by the Glue Crawler.
-- Alternatively, register them manually:

CREATE EXTERNAL TABLE IF NOT EXISTS healthcare_db.department_kpi (
    department          STRING,
    year                INT,
    month               INT,
    total_admissions    BIGINT,
    avg_los_days        DOUBLE,
    avg_wait_minutes    DOUBLE,
    avg_cost_usd        DOUBLE,
    readmissions        BIGINT,
    readmission_rate_pct DOUBLE,
    unique_patients     BIGINT
)
STORED AS PARQUET
LOCATION 's3://healthcare-datalake/gold/department_kpi/'
TBLPROPERTIES ('parquet.compression'='SNAPPY');


-- ── 1. Overall readmission rate by department ────────────────────────────────

SELECT
    department,
    SUM(total_admissions)                                            AS total_admissions,
    SUM(readmissions)                                                AS total_readmissions,
    ROUND(SUM(readmissions) * 100.0 / SUM(total_admissions), 2)     AS readmission_rate_pct,
    ROUND(AVG(avg_los_days), 1)                                      AS avg_length_of_stay_days,
    ROUND(AVG(avg_wait_minutes), 1)                                  AS avg_wait_minutes
FROM healthcare_db.department_kpi
GROUP BY department
ORDER BY readmission_rate_pct DESC;


-- ── 2. Monthly admission trend (all departments) ─────────────────────────────

SELECT
    year,
    month,
    SUM(total_admissions)   AS monthly_admissions,
    SUM(readmissions)       AS monthly_readmissions,
    ROUND(AVG(avg_cost_usd), 2) AS avg_cost_usd
FROM healthcare_db.department_kpi
GROUP BY year, month
ORDER BY year, month;


-- ── 3. Average waiting time by department (Top 5 worst) ─────────────────────

SELECT
    department,
    ROUND(AVG(avg_wait_minutes), 1) AS avg_wait_minutes
FROM healthcare_db.department_kpi
GROUP BY department
ORDER BY avg_wait_minutes DESC
LIMIT 5;


-- ── 4. IoT anomaly rate trend (daily) ────────────────────────────────────────

SELECT
    year,
    month,
    day,
    total_readings,
    total_anomalies,
    anomaly_rate_pct,
    monitored_patients,
    active_devices
FROM healthcare_db.daily_vitals_agg
ORDER BY year, month, day;


-- ── 5. High-risk patients with recent admissions ─────────────────────────────

SELECT
    r.patient_id,
    r.department,
    r.diagnosis,
    r.age,
    r.age_group,
    r.gender,
    r.chronic_conditions,
    r.risk_score,
    r.risk_category,
    r.readmitted_within_30d
FROM healthcare_db.readmission_risk r
WHERE r.risk_category = 'High'
ORDER BY r.risk_score DESC
LIMIT 50;


-- ── 6. Cost analysis: avg cost vs. length of stay by age group ───────────────

SELECT
    age_group,
    COUNT(*)                         AS admissions,
    ROUND(AVG(total_cost_usd), 2)   AS avg_cost_usd,
    ROUND(AVG(length_of_stay_days),1) AS avg_los_days,
    ROUND(AVG(waiting_time_minutes), 1) AS avg_wait_min
FROM healthcare_db.admission_enriched
GROUP BY age_group
ORDER BY avg_cost_usd DESC;


-- ── 7. Gender breakdown per diagnosis ────────────────────────────────────────

SELECT
    diagnosis,
    gender,
    COUNT(*)                                AS count,
    ROUND(AVG(length_of_stay_days), 1)     AS avg_los,
    ROUND(AVG(total_cost_usd), 2)          AS avg_cost
FROM healthcare_db.admission_enriched
GROUP BY diagnosis, gender
ORDER BY diagnosis, gender;


-- ── 8. Bed occupancy by department and month ─────────────────────────────────

SELECT
    department,
    year,
    month,
    SUM(total_admissions)   AS admissions,
    ROUND(AVG(avg_los_days), 1) AS avg_los,
    -- Estimated bed-days consumed (proxy for occupancy)
    ROUND(SUM(total_admissions) * AVG(avg_los_days), 0) AS estimated_bed_days
FROM healthcare_db.department_kpi
GROUP BY department, year, month
ORDER BY department, year, month;


-- ── 9. Devices with highest anomaly detection ────────────────────────────────
-- (Requires silver-level vitals table registered in Athena)

SELECT
    device_id,
    COUNT(*)                               AS total_readings,
    SUM(anomaly_flag)                      AS anomalies_detected,
    ROUND(SUM(anomaly_flag) * 100.0 / COUNT(*), 2) AS anomaly_rate_pct
FROM healthcare_db.iot_vitals
GROUP BY device_id
HAVING SUM(anomaly_flag) > 0
ORDER BY anomaly_rate_pct DESC
LIMIT 20;


-- ── 10. Readmission risk distribution ────────────────────────────────────────

SELECT
    risk_category,
    COUNT(*)   AS patient_count,
    ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM healthcare_db.readmission_risk), 2) AS pct
FROM healthcare_db.readmission_risk
GROUP BY risk_category
ORDER BY patient_count DESC;
