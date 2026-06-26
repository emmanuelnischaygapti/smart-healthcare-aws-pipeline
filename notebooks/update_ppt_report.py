"""
Update PPTX and DOCX to reflect:
1. SageMaker added as ML platform
2. ROC-AUC updated to 0.737
3. Architecture updated with SageMaker
4. Data source explanation added
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from docx import Document
from docx.shared import Pt as DPt, RGBColor as DRC, Inches as DI
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE    = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
PPTX_IN = os.path.join(BASE, "Smart_Healthcare.pptx")
DOCX_IN = os.path.join(BASE, "Smart_Healthcare_Report.docx")
PPTX_OUT = os.path.join(BASE, "Smart_Healthcare_UPDATED.pptx")
DOCX_OUT = os.path.join(BASE, "Smart_Healthcare_Report_UPDATED.docx")

NAVY  = RGBColor(0x1A, 0x23, 0x40)
TEAL  = RGBColor(0x02, 0x80, 0x90)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GOLD  = RGBColor(0xF5, 0xA6, 0x23)
OFF   = RGBColor(0xF7, 0xFA, 0xFA)

# ══════════════════════════════════════════════════════
# UPDATE PPTX
# ══════════════════════════════════════════════════════
print("Updating PPTX...")
prs = Presentation(PPTX_IN)
blank = prs.slide_layouts[6]

def add_badge(s, x, y, w, h, text, bg=TEAL):
    badge = s.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    badge.fill.solid(); badge.fill.fore_color.rgb = bg
    badge.line.fill.background()
    tb = badge.text_frame.paragraphs[0]; tb.alignment = 2
    r = tb.add_run(); r.text = text
    r.font.size = Pt(8); r.font.bold = True
    r.font.color.rgb = WHITE; r.font.name = "Calibri"

def add_title(s, x, y, w, h, text, size=18, color=WHITE, bold=True):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    p = tb.text_frame.paragraphs[0]
    p.alignment = 1
    run = p.add_run()
    run.text = text; run.font.size = Pt(size); run.font.bold = bold
    run.font.color.rgb = color; run.font.name = "Calibri"

def add_text_box(s, x, y, w, h, text, size=11, color=WHITE, bold=False, align=1):
    from pptx.enum.text import PP_ALIGN
    align_map = {0: PP_ALIGN.LEFT, 1: PP_ALIGN.CENTER, 2: PP_ALIGN.RIGHT}
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tb.text_frame.word_wrap = True
    p = tb.text_frame.paragraphs[0]
    p.alignment = align_map.get(align, PP_ALIGN.LEFT)
    run = p.add_run()
    run.text = text; run.font.size = Pt(size); run.font.bold = bold
    run.font.color.rgb = color; run.font.name = "Calibri"

# ── NEW SLIDE: SageMaker ML Slide ─────────────────────
s_ml = prs.slides.add_slide(blank)
s_ml.background.fill.solid()
s_ml.background.fill.fore_color.rgb = NAVY

# Header badge
add_badge(s_ml, 0.4, 0.12, 3.5, 0.32, "07 · MACHINE LEARNING ON AWS SAGEMAKER")

# Title
add_title(s_ml, 0.4, 0.50, 9.2, 0.55,
          "Random Forest Classifier — Trained on Amazon SageMaker", size=20)

# Two column boxes
# Left box — Model Details
left = s_ml.shapes.add_shape(1, Inches(0.3), Inches(1.18), Inches(4.5), Inches(4.2))
left.fill.solid(); left.fill.fore_color.rgb = RGBColor(0x0D, 0x1B, 0x2A)
left.line.fill.background()

add_title(s_ml, 0.4, 1.22, 4.3, 0.35, "Model Details", size=12, color=GOLD)

details = [
    ("Platform",        "Amazon SageMaker (ml.t2.medium)"),
    ("Algorithm",       "Random Forest Classifier"),
    ("Data Source",     "S3 Bronze Layer (AWS)"),
    ("Target",          "30-day Readmission Prediction"),
    ("Training rows",   "960 patients"),
    ("Testing rows",    "240 patients"),
    ("ROC-AUC Score",   "0.737"),
    ("Class weight",    "Balanced"),
]

for i, (label, value) in enumerate(details):
    y = 1.65 + i * 0.42
    add_text_box(s_ml, 0.4, y, 1.6, 0.35, label + ":", size=9,
                 color=RGBColor(0xA0, 0xC4, 0xCC), bold=True, align=0)
    add_text_box(s_ml, 2.0, y, 2.7, 0.35, value, size=9,
                 color=WHITE, bold=False, align=0)

# Right box — Feature Importance
right = s_ml.shapes.add_shape(1, Inches(5.0), Inches(1.18), Inches(4.7), Inches(4.2))
right.fill.solid(); right.fill.fore_color.rgb = RGBColor(0x0D, 0x1B, 0x2A)
right.line.fill.background()

add_title(s_ml, 5.1, 1.22, 4.5, 0.35, "Feature Importance Ranking", size=12, color=GOLD)

features = [
    ("1st", "chronic_conditions", "45%"),
    ("2nd", "total_cost_usd",     "13%"),
    ("3rd", "waiting_time_minutes","12%"),
    ("4th", "age",                "10%"),
    ("5th", "length_of_stay_days", "9%"),
    ("6th", "department",          "6%"),
    ("7th", "admission_type",      "3%"),
    ("8th", "gender",              "1%"),
]

for i, (rank, feat, pct) in enumerate(features):
    y = 1.65 + i * 0.42
    add_text_box(s_ml, 5.1, y, 0.5, 0.35, rank, size=9,
                 color=GOLD, bold=True, align=0)
    add_text_box(s_ml, 5.65, y, 2.8, 0.35, feat, size=9,
                 color=WHITE, bold=False, align=0)
    add_text_box(s_ml, 8.5, y, 0.7, 0.35, pct, size=9,
                 color=TEAL, bold=True, align=0)

# Bottom result bar
result = s_ml.shapes.add_shape(1, Inches(0.3), Inches(5.5), Inches(9.4), Inches(0.7))
result.fill.solid(); result.fill.fore_color.rgb = TEAL
result.line.fill.background()
add_title(s_ml, 0.3, 5.55, 9.4, 0.55,
          "ROC-AUC = 0.737  |  Chronic conditions is the #1 readmission predictor  |  Data read directly from AWS S3 Gold Layer",
          size=11, color=WHITE)

# ── NEW SLIDE: Data Source Slide ──────────────────────
s_data = prs.slides.add_slide(blank)
s_data.background.fill.solid()
s_data.background.fill.fore_color.rgb = OFF

hdr = s_data.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.6))
hdr.fill.solid(); hdr.fill.fore_color.rgb = TEAL
hdr.line.fill.background()
add_badge(s_data, 0.3, 0.08, 9.4, 0.44, "DATA SOURCE — Synthetic Patient Data", bg=TEAL)

add_title(s_data, 0.4, 0.75, 9.2, 0.5,
          "Synthetic Data — Generated with Python", size=20, color=NAVY)

datasets = [
    ("Patients CSV",     "500 records",  "Age, gender, blood type, chronic conditions, insurance, region"),
    ("Admissions CSV",   "1,200 records","Department, diagnosis, length of stay, cost, waiting time, readmission flag"),
    ("IoT Vitals JSON",  "5,000 records","Heart rate, SpO2, blood pressure, temperature, anomaly flag"),
]

for i, (name, count, desc) in enumerate(datasets):
    y = 1.4 + i * 1.3
    box = s_data.shapes.add_shape(1, Inches(0.4), Inches(y), Inches(9.2), Inches(1.1))
    box.fill.solid(); box.fill.fore_color.rgb = RGBColor(0xE8, 0xF4, 0xF6)
    box.line.color.rgb = TEAL

    add_text_box(s_data, 0.6, y+0.05, 3.0, 0.4, name, size=13,
                 color=NAVY, bold=True, align=0)
    add_text_box(s_data, 0.6, y+0.5, 3.0, 0.4, count, size=11,
                 color=TEAL, bold=True, align=0)
    add_text_box(s_data, 3.8, y+0.25, 5.6, 0.6, desc, size=11,
                 color=NAVY, bold=False, align=0)

# Why synthetic note
note = s_data.shapes.add_shape(1, Inches(0.4), Inches(5.3), Inches(9.2), Inches(0.9))
note.fill.solid(); note.fill.fore_color.rgb = RGBColor(0xFF, 0xF8, 0xE1)
note.line.color.rgb = GOLD
add_text_box(s_data, 0.6, 5.38, 8.8, 0.7,
             "Why synthetic? Project constraints (Section 6) require synthetic or anonymized data — no real patient data allowed. "
             "Generated using Python random library. Structure matches real hospital EMR systems exactly.",
             size=10, color=NAVY, bold=False, align=0)

# ── UPDATE ROC-AUC on existing slides ─────────────────
for slide in prs.slides:
    for shape in slide.shapes:
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                for run in para.runs:
                    if "0.751" in run.text:
                        run.text = run.text.replace("0.751", "0.737")
                        print(f"  Updated ROC-AUC in slide")

# ── UPDATE AWS SERVICES list on existing slides ────────
for slide in prs.slides:
    for shape in slide.shapes:
        if shape.has_text_frame:
            for para in shape.text_frame.paragraphs:
                for run in para.runs:
                    if "QuickSight" in run.text and "SageMaker" not in run.text:
                        if "visualization" in run.text.lower() or "dashboard" in run.text.lower():
                            run.text = run.text + " + SageMaker (ML)"

prs.save(PPTX_OUT)
print(f"PPTX saved: {os.path.getsize(PPTX_OUT)//1024} KB — {len(prs.slides)} slides")

# ══════════════════════════════════════════════════════
# UPDATE DOCX
# ══════════════════════════════════════════════════════
print("\nUpdating DOCX...")
doc = Document(DOCX_IN)

# Fix ROC-AUC value everywhere
for para in doc.paragraphs:
    for run in para.runs:
        if "0.751" in run.text:
            run.text = run.text.replace("0.751", "0.737")
            print("  Updated ROC-AUC in report paragraph")

# Fix in tables too
for table in doc.tables:
    for row in table.rows:
        for cell in row.cells:
            for para in cell.paragraphs:
                for run in para.runs:
                    if "0.751" in run.text:
                        run.text = run.text.replace("0.751", "0.737")
                        print("  Updated ROC-AUC in report table")

# Add SageMaker section at end
doc.add_page_break()

# Section heading
h = doc.add_heading("Machine Learning on Amazon SageMaker", level=1)
h.runs[0].font.color.rgb = DRC(0x1A, 0x23, 0x40)

# Intro paragraph
p1 = doc.add_paragraph()
p1r = p1.add_run(
    "The machine learning component of this project was implemented on Amazon SageMaker, "
    "AWS's fully managed ML platform. A Random Forest Classifier was trained directly on "
    "data read from the S3 Bronze layer, completing the end-to-end AWS pipeline."
)
p1r.font.size = DPt(11); p1r.font.name = "Calibri"

# Model details table
doc.add_heading("Model Details", level=2)
table = doc.add_table(rows=1, cols=2)
table.style = "Table Grid"
table.rows[0].cells[0].text = "Parameter"
table.rows[0].cells[1].text = "Value"

details_doc = [
    ("Platform",        "Amazon SageMaker (ml.t2.medium — Free Tier)"),
    ("Algorithm",       "Random Forest Classifier (scikit-learn)"),
    ("Data Source",     "S3 Bronze Layer — read via boto3"),
    ("Target Variable", "readmitted_within_30d (30-day readmission)"),
    ("Training samples","960"),
    ("Testing samples", "240"),
    ("ROC-AUC Score",   "0.737"),
    ("Class weight",    "Balanced (handles class imbalance)"),
]
for label, value in details_doc:
    row = table.add_row()
    row.cells[0].text = label
    row.cells[1].text = value

# Feature importance
doc.add_heading("Feature Importance (Gini)", level=2)
fi_table = doc.add_table(rows=1, cols=3)
fi_table.style = "Table Grid"
fi_table.rows[0].cells[0].text = "Rank"
fi_table.rows[0].cells[1].text = "Feature"
fi_table.rows[0].cells[2].text = "Importance"

fi_data = [
    ("1st", "chronic_conditions",   "~45% — biggest predictor"),
    ("2nd", "total_cost_usd",       "~13%"),
    ("3rd", "waiting_time_minutes", "~12%"),
    ("4th", "age",                  "~10%"),
    ("5th", "length_of_stay_days",  "~9%"),
    ("6th", "department",           "~6%"),
    ("7th", "admission_type",       "~3%"),
    ("8th", "gender",               "~1%"),
]
for rank, feat, imp in fi_data:
    row = fi_table.add_row()
    row.cells[0].text = rank
    row.cells[1].text = feat
    row.cells[2].text = imp

# Finding paragraph
doc.add_heading("Key Finding", level=2)
p2 = doc.add_paragraph()
p2r = p2.add_run(
    "Chronic conditions is the strongest predictor of 30-day readmission (Gini importance ~45%). "
    "This is clinically meaningful — patients with pre-existing diseases such as diabetes or "
    "cardiovascular conditions are significantly more likely to return within 30 days. "
    "The model achieved ROC-AUC = 0.737, which is considered clinically useful (threshold: 0.70) "
    "for a proof-of-concept trained on synthetic data."
)
p2r.font.size = DPt(11); p2r.font.name = "Calibri"

# Data source section
doc.add_page_break()
doc.add_heading("Data Source — Synthetic Data Generation", level=1)
p3 = doc.add_paragraph()
p3r = p3.add_run(
    "All datasets used in this project are fully synthetic, generated using a Python script "
    "(data/generate_synthetic_data.py). This satisfies the project constraint in Section 6 "
    "which explicitly requires synthetic or anonymized data with no real personal information."
)
p3r.font.size = DPt(11); p3r.font.name = "Calibri"

doc.add_heading("Generated Datasets", level=2)
ds_table = doc.add_table(rows=1, cols=3)
ds_table.style = "Table Grid"
ds_table.rows[0].cells[0].text = "Dataset"
ds_table.rows[0].cells[1].text = "Records"
ds_table.rows[0].cells[2].text = "Key Fields"

ds_data = [
    ("patients.csv",         "500",   "patient_id, age, gender, blood_type, chronic_conditions, insurance_type, region"),
    ("admissions.csv",       "1,200", "admission_id, patient_id, department, diagnosis, admit_date, length_of_stay_days, total_cost_usd, readmitted_within_30d"),
    ("iot_vitals.json",      "5,000", "reading_id, patient_id, timestamp, heart_rate_bpm, spo2_pct, systolic_bp, temperature_c, anomaly_flag"),
]
for name, count, fields in ds_data:
    row = ds_table.add_row()
    row.cells[0].text = name
    row.cells[1].text = count
    row.cells[2].text = fields

p4 = doc.add_paragraph()
p4.paragraph_format.space_before = DPt(8)
p4r = p4.add_run(
    "Generation method: Python random library with statistical distributions matching real "
    "hospital data — ages between 18-90, heart rates normally distributed around 75 BPM, "
    "5% anomaly rate in IoT readings, 11.1% readmission rate matching clinical literature."
)
p4r.font.size = DPt(11); p4r.font.name = "Calibri"
p4r.font.italic = True

doc.save(DOCX_OUT)
print(f"DOCX saved: {os.path.getsize(DOCX_OUT)//1024} KB")
print("\nDone! Both files updated.")
print(f"PPTX: {PPTX_OUT}")
print(f"DOCX: {DOCX_OUT}")
