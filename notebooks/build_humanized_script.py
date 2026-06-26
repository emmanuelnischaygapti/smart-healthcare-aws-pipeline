"""
Build Humanized Presentation Script Word Document
"""
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os

BASE = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
OUT  = os.path.join(BASE, "Presentation_Script_Humanized.docx")

doc = Document()

# Page margins
for section in doc.sections:
    section.top_margin    = Inches(1)
    section.bottom_margin = Inches(1)
    section.left_margin   = Inches(1.2)
    section.right_margin  = Inches(1.2)

# ── Colour helpers ────────────────────────────────────────────────────────────
NAVY  = RGBColor(0x1A, 0x23, 0x40)
TEAL  = RGBColor(0x02, 0x80, 0x90)
GOLD  = RGBColor(0xF5, 0xA6, 0x23)
GREY  = RGBColor(0x64, 0x74, 0x8B)
BLACK = RGBColor(0x00, 0x00, 0x00)
RED   = RGBColor(0xC0, 0x00, 0x00)

def para(text="", size=11, bold=False, italic=False, color=BLACK,
         align=WD_ALIGN_PARAGRAPH.LEFT, space_before=0, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after  = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.font.size  = Pt(size)
        r.font.bold  = bold
        r.font.italic = italic
        r.font.color.rgb = color
        r.font.name  = "Calibri"
    return p

def heading(text, level=1):
    if level == 1:
        para(text, size=18, bold=True, color=NAVY, align=WD_ALIGN_PARAGRAPH.CENTER,
             space_before=6, space_after=4)
    elif level == 2:
        para(text, size=13, bold=True, color=TEAL, space_before=14, space_after=3)
    elif level == 3:
        para(text, size=11, bold=True, italic=True, color=GREY, space_before=4, space_after=2)

def divider():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after  = Pt(4)
    r = p.add_run("─" * 72)
    r.font.size = Pt(9)
    r.font.color.rgb = TEAL
    r.font.name = "Calibri"

def stage_dir(text):
    """Stage direction in italics grey."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(2)
    r = p.add_run(f"[{text}]")
    r.font.size   = Pt(10)
    r.font.italic = True
    r.font.color.rgb = GREY
    r.font.name   = "Calibri"

def speech(text):
    """Spoken words in normal black."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after  = Pt(5)
    p.paragraph_format.left_indent  = Inches(0.3)
    r = p.add_run(f'"{text}"')
    r.font.size  = Pt(11)
    r.font.color.rgb = BLACK
    r.font.name  = "Calibri"

def member_banner(name, time, slides):
    """Coloured member banner."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after  = Pt(2)
    r = p.add_run(f"  {name}  |  {time}  |  {slides}  ")
    r.font.size  = Pt(12)
    r.font.bold  = True
    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
    r.font.name  = "Calibri"
    # shading via paragraph XML
    from docx.oxml.ns import qn
    from docx.oxml import OxmlElement
    pPr = p._element.get_or_add_pPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  '1A2340')
    pPr.append(shd)

def tip(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after  = Pt(2)
    p.paragraph_format.left_indent  = Inches(0.3)
    r = p.add_run(f"Tip: {text}")
    r.font.size   = Pt(10)
    r.font.italic = True
    r.font.color.rgb = GOLD
    r.font.name   = "Calibri"

# ══════════════════════════════════════════════════════════════════════════════
# COVER
# ══════════════════════════════════════════════════════════════════════════════
para()
heading("PRESENTATION SCRIPT", level=1)
para("Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare",
     size=13, bold=True, color=TEAL, align=WD_ALIGN_PARAGRAPH.CENTER,
     space_after=4)
para("Cloud Computing & Big Data — S3 Final Project  |  EPITA  |  2026",
     size=10, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=2)
para("Emmanuel Nischay Gapti  ·  Rishi Varma Budime  ·  Manikanta Amareswarapu  ·  Gopichandu Pallapu  ·  Trinath Gurrapusala",
     size=10, italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)
divider()
para("Duration: 10 minutes  |  Format: Live AWS Demo + PowerPoint",
     size=10, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER)
divider()

# ── HOW TO USE ────────────────────────────────────────────────────────────────
heading("HOW TO USE THIS SCRIPT", level=2)
for line in [
    'Text in "quotes" = words you say out loud.',
    "Text in [brackets] = what to do on screen — do not read aloud.",
    "GOLD text = important tips for each member.",
    "Keep the script open on your phone or a second screen while presenting.",
]:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(line)
    r.font.size = Pt(10)
    r.font.name = "Calibri"

doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# MEMBER 1 — GOPICHANDU
# ══════════════════════════════════════════════════════════════════════════════
member_banner("Member 1 — Gopichandu Pallapu", "0:00 – 1:30", "Slides 1, 2, 3")
tip("Be warm and relaxed — you are setting the mood for the whole team.")

heading("SLIDE 1 — Title Slide", level=3)
stage_dir("Click to Slide 1. Stand confidently and smile at the audience.")
speech("Hi everyone! So, my name is Gopichandu, and we are a team of five — Emmanuel, Rishi, Manikanta, Trinath, and myself. Today we're going to show you something we're honestly quite proud of — a smart healthcare pipeline we built on AWS, from scratch.")

heading("SLIDE 2 — Problem Statement", level=3)
stage_dir("Click to Slide 2.")
speech("So let me paint you a picture. Imagine a hospital. Every single day, thousands of things are happening — patients are admitted, monitors are beeping, doctors are writing notes, bills are being generated. All of that data exists, but it's all over the place. Nobody can look at it quickly.")
speech("And the scary part? By the time someone manually puts it all together, the patient who needed attention has already been discharged. Or worse, readmitted.")
speech("That's the real problem we're solving.")

heading("SLIDE 3 — Solution", level=3)
stage_dir("Click to Slide 3.")
speech("So what did we build? We built a fully automated pipeline on AWS that collects this data the moment it comes in, cleans it automatically, and then uses AI to flag which patients are at risk of being readmitted.")
speech("No manual work. No database server. Everything runs on its own, and the cost? Less than 20 cents for this entire demo.")
speech("Now let me hand over to Rishi who'll show you exactly how it all works under the hood.")

divider()

# ══════════════════════════════════════════════════════════════════════════════
# MEMBER 2 — RISHI
# ══════════════════════════════════════════════════════════════════════════════
member_banner("Member 2 — Rishi Varma Budime", "1:30 – 3:30", "Slide 4")
tip("Point to the architecture diagram physically — make it feel like a tour, not a lecture.")

heading("SLIDE 4 — Architecture Diagram", level=3)
stage_dir("Click to Slide 4. Walk up to the screen and point to each layer as you describe it.")
speech("Thanks Gopichandu! So I'm Rishi, and this is probably my favourite slide — the architecture.")
speech("Okay so the whole thing follows what's called a Medallion Architecture — three layers: Bronze, Silver, and Gold.")

stage_dir("Point to Bronze layer on left side of diagram.")
speech("Bronze is where raw data lands first. Patient CSV files, admission records, IoT readings from heart monitors — it all drops into Amazon S3 exactly as it comes. No changes, no filtering.")

stage_dir("Point to Silver layer — middle.")
speech("Then AWS Glue kicks in. It's our ETL engine — it reads everything from Bronze, removes duplicates, fixes type errors, converts it all into Parquet format which is about 5 times faster to query. That's our Silver layer — clean, reliable data.")

stage_dir("Point to Gold layer — right side.")
speech("Gold is where the magic happens. A second Glue job takes the clean data, joins everything together, calculates KPIs per department, assigns risk scores to patients. This is what the dashboard and the AI model read from.")

stage_dir("Point to each service icon: Lambda, Kinesis, Athena, CloudFormation.")
speech("Lambda handles the triggering — the moment data hits S3, it starts the pipeline automatically. Kinesis handles real-time IoT streams. Athena lets us run SQL directly on S3 — no database to manage. And CloudFormation? That deployed this entire setup with one single command.")
speech("Manikanta is going to show all of this running live on our actual AWS account right now.")

divider()

# ══════════════════════════════════════════════════════════════════════════════
# MEMBER 3 — MANIKANTA
# ══════════════════════════════════════════════════════════════════════════════
member_banner("Member 3 — Manikanta Amareswarapu", "3:30 – 5:30", "LIVE AWS DEMO")
tip("Click slowly and narrate as you go — give people time to follow along on screen.")

heading("LIVE DEMO — S3 Data Lake", level=3)
stage_dir("Switch to browser. Open AWS S3 console. Navigate to healthcare-pipeline-datalake-dev-372382049181.")
speech("Thank you Rishi! So I'm Manikanta, and what you're about to see is not a screenshot or a simulation — this is our actual AWS account, live.")

stage_dir("Click on bronze/ folder. Show the three subfolders: patients/, admissions/, iot_vitals/.")
speech("Here's our S3 data lake. This Bronze folder has our raw input data — 500 patient records, 1,200 hospital admissions, and 5,000 readings from simulated IoT heart monitors.")

stage_dir("Navigate back and click silver/ folder. Show partitioned Parquet files.")
speech("After Glue Job 1 ran, all of that landed here in Silver — cleaned, deduplicated, partitioned by month. You can see the folder structure it created automatically.")

stage_dir("Navigate back and click gold/ folder. Show the four analytics tables.")
speech("And this is Gold. Four analytics-ready tables — department KPIs, enriched admissions, daily vitals aggregates, and patient risk scores. All generated without us writing a single line of SQL.")

heading("LIVE DEMO — AWS Glue Jobs", level=3)
stage_dir("Switch to AWS Glue console. Click 'ETL Jobs'. Show both jobs with SUCCEEDED status.")
speech("Now let me show you the Glue jobs.")
speech("Both jobs — bronze-to-silver and silver-to-gold — show SUCCEEDED. They ran on 24th June. The full pipeline executed automatically after we uploaded the data. We didn't touch anything after that.")
speech("That's the whole point — once it's set up, it just runs.")
speech("Over to Emmanuel now for the queries and the dashboard.")

divider()

# ══════════════════════════════════════════════════════════════════════════════
# MEMBER 4 — EMMANUEL
# ══════════════════════════════════════════════════════════════════════════════
member_banner("Member 4 — Emmanuel Nischay Gapti", "5:30 – 7:30", "Athena + QuickSight")
tip("Pause after the query results load — let the audience read the numbers before you continue.")

heading("LIVE DEMO — Amazon Athena", level=3)
stage_dir("Switch to AWS Athena console. Make sure healthcare_analytics database is selected.")
speech("Thanks Manikanta! I'm Emmanuel, and I want to show you something cool — I'm going to run a live SQL query on our data right now, with zero database setup.")

stage_dir("Type the following query slowly in the Athena editor:")
p = doc.add_paragraph()
p.paragraph_format.left_indent  = Inches(0.4)
p.paragraph_format.space_after  = Pt(4)
from docx.oxml.ns import qn as _qn
from docx.oxml import OxmlElement as _OxmlElement
pPr2 = p._element.get_or_add_pPr()
shd2 = _OxmlElement('w:shd')
shd2.set(_qn('w:val'),   'clear')
shd2.set(_qn('w:color'), 'auto')
shd2.set(_qn('w:fill'),  'F0F4F8')
pPr2.append(shd2)
r2 = p.add_run(
    "SELECT department,\n"
    "       COUNT(*) as total_admissions,\n"
    "       ROUND(100.0 * SUM(readmitted_within_30d) / COUNT(*), 2)\n"
    "         as readmission_rate\n"
    "FROM healthcare_analytics.admissions_silver\n"
    "GROUP BY department\n"
    "ORDER BY readmission_rate DESC;"
)
r2.font.name = "Courier New"
r2.font.size = Pt(9)
r2.font.color.rgb = NAVY

stage_dir("Click Run. Wait for results to appear.")
speech("And... there we go. Results in under 3 seconds. Oncology has the highest readmission rate at 12.7%, followed by Emergency and Orthopedics. Athena is reading directly from our S3 Parquet files — no server, no setup, just a query.")

heading("LIVE DEMO — Amazon QuickSight Dashboard", level=3)
stage_dir("Switch to QuickSight. Open the published dashboard.")
speech("Now this is what I really wanted to show you — our QuickSight dashboard.")

for sheet, desc in [
    ("Sheet 1", "Readmission Rate by Department. Oncology and Emergency are the ones the system flags immediately."),
    ("Sheet 2", "Monthly Admission Trend across the 1,200 admissions we processed."),
    ("Sheet 4", "Total Admissions by Department — Emergency handles the most volume."),
    ("Sheet 5", "Average Cost by Department. Really useful for hospital finance teams."),
    ("Sheet 6", "Cost versus Length of Stay. Longer you stay, the higher the bill — and the higher your readmission risk."),
    ("Sheets 7, 8, 9", "Readmission breakdown, admission types, and bed occupancy."),
]:
    stage_dir(f"Click {sheet}.")
    speech(f"{sheet} — {desc}")

speech("Eight charts, all live, all updating automatically whenever new data flows through the pipeline.")
speech("Trinath will now wrap up with our AI model and the results.")

divider()

# ══════════════════════════════════════════════════════════════════════════════
# MEMBER 5 — TRINATH
# ══════════════════════════════════════════════════════════════════════════════
member_banner("Member 5 — Trinath Gurrapusala", "7:30 – 10:00", "ML Chart + Conclusion Slides")
tip("Build up to the ROC-AUC number — don't rush it. That number is your punchline.")

heading("ML Chart — Feature Importance & Confusion Matrix", level=3)
stage_dir("Open 06_ml_model.png from notebooks/dashboard_output/ OR switch to the chart slide in PowerPoint.")
speech("Thanks Emmanuel! So I'm Trinath, and this is the part of the project I find most interesting — the AI.")
speech("We trained a Random Forest Classifier to predict which patients will be readmitted within 30 days of discharge. That's genuinely hard to predict, and getting it right could save lives.")

stage_dir("Point to left chart — Feature Importance bar chart.")
speech("On this side you can see Feature Importance — basically, which factors the model found most useful. Length of stay is the biggest predictor, followed by age and total cost. If you think about it, that makes complete clinical sense — the longer someone was admitted, the more serious their condition likely was.")

stage_dir("Point to right chart — Confusion Matrix.")
speech("On the right is the Confusion Matrix, showing how the model performed on patient data it had never seen before during training.")
speech("Our model achieved a ROC-AUC score of 0.751. In medical AI, anything above 0.7 is considered clinically useful — so we're in a solid range for a proof-of-concept.")

heading("Results Summary Slide", level=3)
stage_dir("Switch to PowerPoint. Click to Results slide.")
speech("Let me quickly summarize what the pipeline actually produced:")

results = [
    ("Patients processed", "500"),
    ("Admissions analyzed", "1,200"),
    ("IoT readings processed", "5,000"),
    ("Readmission rate detected", "11.1%"),
    ("High-risk patients flagged", "36.2%"),
    ("IoT anomalies caught", "5.3%"),
    ("ML model ROC-AUC", "0.751"),
    ("Total AWS cost for this demo", "Less than $0.20"),
]
for label, value in results:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    r_l = p.add_run(f"{label}: ")
    r_l.font.size = Pt(11); r_l.font.name = "Calibri"
    r_v = p.add_run(value)
    r_v.font.size = Pt(11); r_v.font.bold = True
    r_v.font.color.rgb = TEAL; r_v.font.name = "Calibri"

heading("Conclusion Slide", level=3)
stage_dir("Click to final Conclusion slide.")
speech("So to wrap up — what we built is a fully automated, serverless, AI-powered healthcare analytics system that runs on AWS Free Tier.")
speech("In a real hospital, this would flag high-risk patients every morning. Nurses would get alerts when vitals are abnormal. Hospital managers would have instant visibility into which departments are struggling — all automatically, all in real time.")
speech("We did all of this with Python, AWS, and honestly a lot of late nights — but we're proud of what came out.")
speech("Thank you so much for listening. We're happy to answer any questions!")

divider()
doc.add_page_break()

# ══════════════════════════════════════════════════════════════════════════════
# Q&A CHEAT SHEET
# ══════════════════════════════════════════════════════════════════════════════
heading("Q&A CHEAT SHEET", level=1)
para("Keep this page handy. If the professor asks a question, find it below.",
     size=10, italic=True, color=GREY, align=WD_ALIGN_PARAGRAPH.CENTER)
para()

qa_pairs = [
    (
        "Is this real patient data?",
        "It's synthetic — we generated 500 patients and 1,200 admissions using Python — but the structure matches real hospital EMR systems exactly. The pipeline would work identically with real data."
    ),
    (
        "Why AWS and not Azure or GCP?",
        "AWS has the most mature healthcare data tooling, and the Free Tier made it practical for us to actually deploy and test the full system, not just simulate it."
    ),
    (
        "How much would this cost in a real hospital?",
        "For a mid-size hospital processing a few thousand patients a month, roughly $40–60 per month. That's dramatically cheaper than any on-premise data warehouse solution."
    ),
    (
        "Why Random Forest and not a neural network?",
        "For structured tabular data like ours — age, diagnosis codes, length of stay — Random Forest consistently outperforms neural networks and is much easier to explain to a doctor. Interpretability matters in healthcare."
    ),
    (
        "How did you build the charts?",
        "We used Python with matplotlib and seaborn to generate the charts locally from our Gold layer data, and published them to Amazon QuickSight as a live dashboard connected to Athena."
    ),
    (
        "What is the Medallion Architecture?",
        "It's an industry-standard data lake pattern with three layers: Bronze for raw data, Silver for cleaned data, and Gold for analytics-ready aggregated data. Companies like Databricks and AWS recommend it."
    ),
    (
        "What does ROC-AUC mean?",
        "ROC-AUC measures how well the model separates positive and negative cases. A score of 0.5 means random guessing, 1.0 is perfect. Our 0.751 means the model correctly ranks a readmission patient above a non-readmission patient 75% of the time."
    ),
    (
        "Can this scale to a real hospital?",
        "Yes. We'd replace synthetic data with real EMR feeds, connect Kinesis to actual IoT devices, and add HIPAA-compliant encryption on S3. The architecture is already serverless and scales automatically with AWS."
    ),
]

for question, answer in qa_pairs:
    p_q = doc.add_paragraph()
    p_q.paragraph_format.space_before = Pt(8)
    p_q.paragraph_format.space_after  = Pt(2)
    rq = p_q.add_run(f"Q: {question}")
    rq.font.size = Pt(11); rq.font.bold = True
    rq.font.color.rgb = NAVY; rq.font.name = "Calibri"

    p_a = doc.add_paragraph()
    p_a.paragraph_format.space_after = Pt(4)
    p_a.paragraph_format.left_indent = Inches(0.3)
    ra = p_a.add_run(f"A: {answer}")
    ra.font.size = Pt(11); ra.font.color.rgb = BLACK; ra.font.name = "Calibri"

divider()

# ══════════════════════════════════════════════════════════════════════════════
# MASTER TIMELINE
# ══════════════════════════════════════════════════════════════════════════════
heading("MASTER TIMELINE", level=1)

from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def add_table_row(table, cells_data, header=False):
    row = table.add_row()
    bg  = "1A2340" if header else None
    for i, (cell, width) in enumerate(zip(cells_data, [1.1, 1.3, 2.0, 3.1])):
        tc = row.cells[i]
        tc.text = cell
        tc.width = Inches(width)
        for para_ in tc.paragraphs:
            para_.alignment = WD_ALIGN_PARAGRAPH.LEFT
            for run_ in para_.runs:
                run_.font.size = Pt(10 if not header else 10)
                run_.font.bold = header
                run_.font.name = "Calibri"
                run_.font.color.rgb = RGBColor(0xFF,0xFF,0xFF) if header else BLACK
        if bg:
            tcPr = tc._element.get_or_add_tcPr()
            shd = OxmlElement('w:shd')
            shd.set(qn('w:val'), 'clear')
            shd.set(qn('w:color'), 'auto')
            shd.set(qn('w:fill'), bg)
            tcPr.append(shd)

tbl = doc.add_table(rows=0, cols=4)
tbl.style = "Table Grid"

add_table_row(tbl, ["Time", "Member", "Action", "Where"], header=True)
timeline_rows = [
    ("0:00", "Gopichandu", "Title slide intro", "PowerPoint Slide 1"),
    ("0:20", "Gopichandu", "Problem statement", "PowerPoint Slide 2"),
    ("0:55", "Gopichandu", "Solution overview", "PowerPoint Slide 3"),
    ("1:30", "Rishi", "Architecture walkthrough", "PowerPoint Slide 4"),
    ("3:30", "Manikanta", "S3 Bronze folder demo", "Browser — S3"),
    ("3:50", "Manikanta", "S3 Silver folder demo", "Browser — S3"),
    ("4:10", "Manikanta", "S3 Gold folder demo", "Browser — S3"),
    ("4:30", "Manikanta", "Glue jobs — SUCCEEDED", "Browser — AWS Glue"),
    ("5:30", "Emmanuel", "Live Athena query", "Browser — Athena"),
    ("6:15", "Emmanuel", "QuickSight Sheets 1, 2, 4", "Browser — QuickSight"),
    ("6:45", "Emmanuel", "QuickSight Sheets 5, 6, 7, 8, 9", "Browser — QuickSight"),
    ("7:30", "Trinath", "ML chart explanation", "PNG / PowerPoint"),
    ("8:30", "Trinath", "Results summary", "PowerPoint — Results slide"),
    ("9:30", "Trinath", "Conclusion", "PowerPoint — Final slide"),
    ("9:50", "All", "\"Thank you, any questions?\"", "Face the audience"),
]
for row in timeline_rows:
    add_table_row(tbl, list(row))

para()
para("Good luck! You've got this.", size=12, bold=True, color=TEAL,
     align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10)

# ── Save ──────────────────────────────────────────────────────────────────────
doc.save(OUT)
print(f"Saved: {OUT}")
print(f"Size:  {os.path.getsize(OUT) // 1024} KB")
