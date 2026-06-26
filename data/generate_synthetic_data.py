"""
Synthetic Healthcare Data Generator
Generates patient records, admissions, and IoT vitals for the Smart Healthcare Pipeline.
Run locally to produce CSV/JSON files before uploading to S3.
"""

import csv
import json
import random
import os
from datetime import datetime, timedelta

random.seed(42)

DEPARTMENTS = ["Cardiology", "Neurology", "Orthopedics", "Emergency", "Oncology", "Pediatrics"]
DIAGNOSES   = ["Heart Failure", "Stroke", "Fracture", "Sepsis", "Pneumonia", "Diabetes", "Hypertension"]
GENDERS     = ["M", "F"]

N_PATIENTS   = 500
N_ADMISSIONS = 1200
N_IOT        = 5000

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "sample_data")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ── Patients ──────────────────────────────────────────────────────────────────

def generate_patients(n=N_PATIENTS):
    patients = []
    for i in range(1, n + 1):
        dob = datetime(1940, 1, 1) + timedelta(days=random.randint(0, 29200))
        patients.append({
            "patient_id": f"P{i:05d}",
            "age": (datetime(2024, 1, 1) - dob).days // 365,
            "gender": random.choice(GENDERS),
            "blood_type": random.choice(["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]),
            "chronic_conditions": random.randint(0, 4),
            "insurance_type": random.choice(["Public", "Private", "None"]),
            "region": random.choice(["North", "South", "East", "West", "Central"]),
        })
    return patients

# ── Admissions ────────────────────────────────────────────────────────────────

def generate_admissions(patients, n=N_ADMISSIONS):
    admissions = []
    for i in range(1, n + 1):
        patient = random.choice(patients)
        admit_dt = datetime(2023, 1, 1) + timedelta(days=random.randint(0, 364))
        los = random.randint(1, 21)           # length of stay in days
        discharge_dt = admit_dt + timedelta(days=los)
        readmitted = 1 if (random.random() < 0.18 and patient["chronic_conditions"] > 1) else 0
        admissions.append({
            "admission_id": f"A{i:06d}",
            "patient_id": patient["patient_id"],
            "department": random.choice(DEPARTMENTS),
            "diagnosis": random.choice(DIAGNOSES),
            "admit_date": admit_dt.strftime("%Y-%m-%d"),
            "discharge_date": discharge_dt.strftime("%Y-%m-%d"),
            "length_of_stay_days": los,
            "readmitted_within_30d": readmitted,
            "admission_type": random.choice(["Emergency", "Elective", "Urgent"]),
            "total_cost_usd": round(random.uniform(1500, 85000), 2),
            "bed_number": random.randint(1, 300),
            "waiting_time_minutes": random.randint(5, 360),
        })
    return admissions

# ── IoT Vital Signs ───────────────────────────────────────────────────────────

def generate_iot_vitals(patients, n=N_IOT):
    vitals = []
    base_ts = datetime(2024, 1, 1)
    for i in range(n):
        patient = random.choice(patients)
        ts = base_ts + timedelta(minutes=i * 5)
        heart_rate = random.gauss(75, 18)
        spo2       = random.gauss(97, 2)
        systolic   = random.gauss(120, 20)
        diastolic  = random.gauss(80, 12)
        temp       = random.gauss(36.8, 0.7)
        anomaly    = 1 if (heart_rate > 120 or heart_rate < 45 or spo2 < 90) else 0
        vitals.append({
            "reading_id": f"V{i+1:07d}",
            "patient_id": patient["patient_id"],
            "timestamp": ts.strftime("%Y-%m-%dT%H:%M:%S"),
            "device_id": f"DEV{random.randint(1, 50):03d}",
            "heart_rate_bpm": round(heart_rate, 1),
            "spo2_pct": round(min(100, max(80, spo2)), 1),
            "systolic_bp": round(systolic, 1),
            "diastolic_bp": round(diastolic, 1),
            "temperature_c": round(temp, 2),
            "respiratory_rate": round(random.gauss(16, 3), 1),
            "anomaly_flag": anomaly,
        })
    return vitals

# ── Write files ───────────────────────────────────────────────────────────────

def write_csv(rows, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  Wrote {len(rows):,} rows → {path}")

def write_json(rows, filename):
    path = os.path.join(OUTPUT_DIR, filename)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2)
    print(f"  Wrote {len(rows):,} records → {path}")

if __name__ == "__main__":
    print("Generating synthetic healthcare data …")
    patients   = generate_patients()
    admissions = generate_admissions(patients)
    vitals     = generate_iot_vitals(patients)

    write_csv(patients,   "patients.csv")
    write_csv(admissions, "admissions.csv")
    write_json(vitals,    "iot_vitals.json")

    # Also write vitals as newline-delimited JSON for Kinesis Firehose simulation
    path = os.path.join(OUTPUT_DIR, "iot_vitals_ndjson.json")
    with open(path, "w", encoding="utf-8") as f:
        for record in vitals:
            f.write(json.dumps(record) + "\n")
    print(f"  Wrote {len(vitals):,} records → {path}")
    print("Done.")
