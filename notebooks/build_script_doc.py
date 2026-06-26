"""
Builds the presentation script Word document with all 5 members.
"""
import os
from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project\Presentation_Script.docx"

doc = Document()

# ── Page margins ────────────────────────────────────────────────────────────
section = doc.sections[0]
section.top_margin    = Inches(1)
section.bottom_margin = Inches(1)
section.left_margin   = Inches(1.2)
section.right_margin  = Inches(1.2)

# ── Helper functions ─────────────────────────────────────────────────────────
def add_para(text, size=11, bold=False, italic=False,
             color=(0x1A,0x23,0x40), align=WD_ALIGN_PARAGRAPH.LEFT,
             space_before=0, space_after=6):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after  = Pt(space_after)
    if text:
        r = p.add_run(text)
        r.font.size  = Pt(size)
        r.font.bold  = bold
        r.font.italic = italic
        r.font.name  = "Calibri"
        r.font.color.rgb = RGBColor(*color)
    return p

def add_heading(text, level=1):
    colors = {
        1: (0x02,0x80,0x90),   # teal
        2: (0x1A,0x23,0x40),   # navy
        3: (0x02,0x80,0x90),   # teal
    }
    sizes  = {1: 18, 2: 14, 3: 12}
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(14 if level==1 else 8)
    p.paragraph_format.space_after  = Pt(4)
    r = p.add_run(text)
    r.font.size  = Pt(sizes[level])
    r.font.bold  = True
    r.font.name  = "Calibri"
    r.font.color.rgb = RGBColor(*colors[level])
    return p

def add_divider():
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after  = Pt(6)
    pPr = p._element.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single')
    bottom.set(qn('w:sz'), '6')
    bottom.set(qn('w:space'), '1')
    bottom.set(qn('w:color'), '028090')
    pBdr.append(bottom)
    pPr.append(pBdr)

def add_bullet(text, size=11):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(3)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.name = "Calibri"
    r.font.color.rgb = RGBColor(0x1A,0x23,0x40)

def add_note(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.left_indent = Inches(0.3)
    r = p.add_run(text)
    r.font.size   = Pt(10)
    r.font.italic = True
    r.font.name   = "Calibri"
    r.font.color.rgb = RGBColor(0x64,0x74,0x8B)

def add_code(text):
    p = doc.add_paragraph()
    p.paragraph_format.space_after  = Pt(4)
    p.paragraph_format.left_indent  = Inches(0.3)
    p.paragraph_format.right_indent = Inches(0.3)
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  'EFF6F7')
    pPr = p._element.get_or_add_pPr()
    pPr.append(shd)
    r = p.add_run(text)
    r.font.size = Pt(9)
    r.font.name = "Courier New"
    r.font.color.rgb = RGBColor(0x02,0x80,0x90)

def add_table_row(table, col1, col2, col3="", header=False):
    row = table.add_row()
    cells = row.cells
    data = [col1, col2, col3] if col3 else [col1, col2]
    for i, (cell, text) in enumerate(zip(cells, data)):
        cell.text = text
        for para in cell.paragraphs:
            para.alignment = WD_ALIGN_PARAGRAPH.CENTER if i > 0 else WD_ALIGN_PARAGRAPH.LEFT
            for run in para.runs:
                run.font.size = Pt(10)
                run.font.bold = True if header else False
                run.font.name = "Calibri"
                run.font.color.rgb = RGBColor(0xFF,0xFF,0xFF) if header else RGBColor(0x1A,0x23,0x40)
        if header:
            tc = cell._tc
            tcPr = tc.get_or_add_tcPr()
            shd = OxmlElement('w:shd')
            shd.set(qn('w:val'),   'clear')
            shd.set(qn('w:color'), 'auto')
            shd.set(qn('w:fill'),  '028090')
            tcPr.append(shd)

# ════════════════════════════════════════════════════════════════════════════
# COVER PAGE
# ════════════════════════════════════════════════════════════════════════════
p_title = doc.add_paragraph()
p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_title.paragraph_format.space_before = Pt(40)
p_title.paragraph_format.space_after  = Pt(6)
r = p_title.add_run("PRESENTATION SCRIPT")
r.font.size = Pt(24); r.font.bold = True; r.font.name = "Calibri"
r.font.color.rgb = RGBColor(0x02,0x80,0x90)

add_para("Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare",
         size=14, bold=True, color=(0x1A,0x23,0x40),
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)

add_para("S3 Final Project  |  Cloud Computing & Big Data  |  EPITA  |  2026",
         size=10, italic=True, color=(0x64,0x74,0x8B),
         align=WD_ALIGN_PARAGRAPH.CENTER, space_after=20)

add_divider()

add_para("GROUP MEMBERS", size=10, bold=True, color=(0x02,0x80,0x90),
         align=WD_ALIGN_PARAGRAPH.CENTER, space_before=10, space_after=4)

members = [
    ("1", "Gopichandu Pallapu",        "Introduction & Problem Statement"),
    ("2", "Rishi Varma Budime",         "Architecture & AWS Services"),
    ("3", "Manikanta Amareswarapu",     "Data Pipeline & ETL Demo"),
    ("4", "Emmanuel Nischay Gapti",     "Dashboard & Live Athena Demo"),
    ("5", "Trinath Gurrapusala",        "ML Model, Results & Conclusion"),
]

tbl = doc.add_table(rows=1, cols=3)
tbl.style = 'Table Grid'
tbl.columns[0].width = Inches(0.4)
tbl.columns[1].width = Inches(2.8)
tbl.columns[2].width = Inches(3.2)
add_table_row(tbl, "#", "Name", "Topic", header=True)
for num, name, topic in members:
    add_table_row(tbl, num, name, topic)

add_para("", space_before=10)
add_para("Total Presentation Time: ~20 minutes  (3 min intro + 4×4 min sections)",
         size=10, italic=True, color=(0x64,0x74,0x8B),
         align=WD_ALIGN_PARAGRAPH.CENTER)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# MEMBER 1 — GOPICHANDU
# ════════════════════════════════════════════════════════════════════════════
add_heading("MEMBER 1 — Gopichandu Pallapu")
add_heading("Topic: Introduction & Problem Statement  |  Slides: 1–3  |  Time: 3 minutes", level=2)
add_divider()

add_note("*(Stand up, face the audience, speak confidently)*")
add_para('"Good morning/afternoon everyone. My name is Gopichandu Pallapu, and on behalf of our group I would like to welcome you to our S3 Final Project presentation."')
add_para('"Our group members are — Emmanuel Nischay Gapti, Rishi Varma Budime, Manikanta Amareswarapu, Trinath Gurrapusala, and myself Gopichandu Pallapu."')
add_para('"Our project is called — Smart Healthcare Data Analytics and AI Pipeline — built entirely on Amazon Web Services."')
add_note("*(Click to Slide 2)*")
add_para('"Let me start with a simple question. Imagine you are a doctor in a busy hospital. Every single day, hundreds of patients are admitted. Thousands of heart monitors are sending readings every second. Billing systems are recording costs. Lab results are coming in continuously."')
add_para('"All this data exists — but it is scattered across different systems, in different formats, and impossible to analyze quickly."')
add_para('"By the time someone manually puts it all together in a spreadsheet, the patient has already been discharged. Or worse — a patient who was about to deteriorate was never flagged in time."')
add_para('"This is the reality in most hospitals today. Data is everywhere but insights are nowhere. And this is the problem we decided to solve."')
add_note("*(Click to Slide 3)*")
add_para('"Our solution is a fully automated, cloud-based data pipeline that does four things:"')
add_bullet("First — it collects hospital data the moment it arrives")
add_bullet("Second — it cleans and organizes it automatically with no human effort")
add_bullet("Third — it analyzes it using big data tools to find patterns")
add_bullet("Fourth — it uses Artificial Intelligence to predict which patients are at risk of being readmitted")
add_para('"And everything is displayed on a dashboard so doctors and managers can act on these insights immediately."')
add_para('"The entire system runs on AWS Free Tier — meaning a hospital could deploy this for almost zero cost."')
add_para('"I will now hand over to Rishi, who will walk you through how we designed and built this system."')

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# MEMBER 2 — RISHI
# ════════════════════════════════════════════════════════════════════════════
add_heading("MEMBER 2 — Rishi Varma Budime")
add_heading("Topic: Architecture & AWS Services  |  Slides: 4–6  |  Time: 4 minutes", level=2)
add_divider()

add_para('"Thank you Gopichandu. My name is Rishi Varma Budime and I will explain the architecture and the AWS services we used to build this system."')
add_note("*(Click to Slide 4 — Architecture Diagram)*")
add_para('"This is our full pipeline architecture. At first glance it looks complex — but let me break it down in a simple way."')
add_para('"We follow what is called the Medallion Architecture — a three-layer approach to organizing data. Think of it like refining raw gold ore into pure gold."')
add_note("*(Point to each layer on the diagram)*")
add_bullet("Bronze Layer — raw data arrives exactly as it comes. Messy, unformatted, possibly with errors. Think of it like a raw ingredient warehouse.")
add_bullet("Silver Layer — an automated cleaning process removes duplicates, fixes errors, and organizes the data. Think of it like a kitchen where ingredients are washed and prepared.")
add_bullet("Gold Layer — clean data is joined and transformed into analytics-ready tables. Think of it like a finished meal — ready to serve.")
add_note("*(Click to Slide 5)*")
add_para('"Now let me explain which AWS service handles each part of the pipeline."')
add_bullet("Amazon S3 — our data lake, like a hard drive in the cloud. All Bronze, Silver and Gold data lives here.")
add_bullet("AWS Lambda — our automation trigger. The moment a file is uploaded to S3, Lambda wakes up and starts the pipeline automatically.")
add_bullet("Amazon Kinesis Data Firehose — our real-time streaming layer. Like a conveyor belt that catches thousands of IoT readings per second and delivers them in batches to S3.")
add_bullet("AWS Glue — runs our ETL jobs using PySpark. Job 1 cleans the data, Job 2 aggregates and analyzes it.")
add_bullet("Amazon Athena — lets us run SQL queries directly on S3 files with no database server needed. Results in seconds.")
add_bullet("AWS CloudFormation — our entire infrastructure defined in a single YAML file, deployed with one command. This is Infrastructure as Code.")
add_bullet("Amazon CloudWatch — our daily alarm clock. Triggers the pipeline automatically every morning.")
add_note("*(Click to Slide 6)*")
add_para('"All of these services are deployed live on our AWS account — which Manikanta will now demonstrate."')
add_para('"Over to you Manikanta."')

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# MEMBER 3 — MANIKANTA
# ════════════════════════════════════════════════════════════════════════════
add_heading("MEMBER 3 — Manikanta Amareswarapu")
add_heading("Topic: Data Pipeline & ETL Demo  |  Slides: 7–9  |  Time: 4 minutes", level=2)
add_divider()

add_para('"Thank you Rishi. My name is Manikanta Amareswarapu and I will walk you through the actual data and show you the pipeline running live on AWS."')
add_note("*(Click to Slide 7)*")
add_para('"First, let me tell you about the data we used. Since this is a proof of concept, we generated synthetic hospital data that accurately mirrors real-world hospital records."')
add_para('"We created three datasets:"')
add_bullet("500 patient records — age, gender, medical history and chronic conditions")
add_bullet("1,200 hospital admissions — department, diagnosis, length of stay, cost, and whether they were readmitted within 30 days")
add_bullet("5,000 IoT vital sign readings — heart rate, blood pressure, oxygen levels and temperature from simulated bedside monitors")
add_note("*(Click to Slide 8)*")
add_para('"Now let me explain what our two Glue ETL jobs actually do to this data."')
add_para('"Glue Job 1 — Bronze to Silver:"', bold=True)
add_bullet("Reads raw CSV and JSON files from S3")
add_bullet("Removes duplicate records")
add_bullet("Fixes data types — dates become proper dates, costs become decimals")
add_bullet("Filters out corrupted or null readings")
add_bullet("Converts everything to Parquet format — 10 times faster to query than CSV")
add_bullet("Partitions data by year and month for efficient storage and retrieval")
add_para('"Glue Job 2 — Silver to Gold:"', bold=True)
add_bullet("Joins admissions table with patients table to create enriched records")
add_bullet("Calculates department KPIs — readmission rate, average wait time, average cost")
add_bullet("Aggregates IoT readings into daily summaries per patient")
add_bullet("Assigns a risk score — Low, Medium or High — to every patient")
add_note("*(Switch to browser — AWS S3 console)*")
add_para('"Let me show you this live on our AWS account right now."')
add_note("*(Navigate to S3 bucket — healthcare-pipeline-datalake-dev-372382049181)*")
add_para('"Here is our S3 data lake. You can see the Bronze folder with our raw input files. The Silver folder with cleaned Parquet files. And the Gold folder — with four analytics tables: department KPIs, enriched admissions, daily vitals, and readmission risk scores."')
add_note("*(Navigate to Glue console)*")
add_para('"And here in AWS Glue you can see both our jobs — both with status SUCCEEDED, run on 24th June 2026. The pipeline worked perfectly end to end."')
add_para('"I will now hand over to Emmanuel who will show you the analytics outputs and run a live query."')

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# MEMBER 4 — EMMANUEL
# ════════════════════════════════════════════════════════════════════════════
add_heading("MEMBER 4 — Emmanuel Nischay Gapti")
add_heading("Topic: Dashboard & Live Athena Demo  |  Slides: 9–11  |  Time: 4 minutes", level=2)
add_divider()

add_para('"Thank you Manikanta. My name is Emmanuel Nischay Gapti and I will show you the actual outputs and insights our pipeline produced."')
add_note("*(Click to Slide 9 — Dashboard Overview)*")
add_para('"This is our analytics dashboard — 8 visualizations automatically generated from the data processed by our pipeline."')
add_note("*(Open chart 01_dept_kpi.png)*")
add_para('"Chart 1 — Department KPIs. ICU has the highest readmission rate at 12.7% and Emergency at 12.3%. Without this system, a manager would have no easy way to see this. With our pipeline, it is visible instantly."')
add_note("*(Open chart 02_monthly_trend.png)*")
add_para('"Chart 2 — Monthly Admission Trends. This shows how patient volume changes across 12 months. Hospital administrators can use this to plan staffing and resources months in advance."')
add_note("*(Open chart 03_iot_anomalies.png)*")
add_para('"Chart 3 — IoT Anomalies. Our system analyzed 5,000 vital sign readings and detected that 5.3% were abnormal. In a real hospital, these would trigger instant alerts to the nursing station."')
add_note("*(Open chart 07_risk_distribution.png)*")
add_para('"Chart 7 — Risk Distribution. Our AI model classified every patient into Low, Medium or High risk. 36.2% of patients are High Risk — doctors can now focus extra attention on these patients before they deteriorate."')
add_note("*(Switch to Athena console in browser)*")
add_para('"Now I want to show you a live SQL query running on our real AWS data right now."')
add_note("*(Slowly type the query — do not paste it)*")
add_code("SELECT department,\n       COUNT(*) as total_admissions,\n       ROUND(100.0 * SUM(readmitted_within_30d) / COUNT(*), 2) as readmission_rate_pct\nFROM healthcare_analytics.admissions_silver\nGROUP BY department\nORDER BY readmission_rate_pct DESC;")
add_para('"Look at that — results in under 3 seconds. ICU 12.7%, Emergency 12.3%, Orthopedics 11.7% — real numbers from our live pipeline on AWS. No database server. Athena queries the Parquet files in S3 directly."')
add_para('"Let me run one more — average treatment cost by department:"')
add_code("SELECT department,\n       ROUND(AVG(total_cost_usd), 0) as avg_cost_usd,\n       ROUND(AVG(length_of_stay_days), 1) as avg_stay_days\nFROM healthcare_analytics.admissions_silver\nGROUP BY department\nORDER BY avg_cost_usd DESC;")
add_para('"This gives hospital finance teams instant visibility into where money is being spent — something that previously required weeks of manual reporting."')
add_para('"I will now hand over to Trinath for our final section — the AI model and project conclusion."')

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# MEMBER 5 — TRINATH
# ════════════════════════════════════════════════════════════════════════════
add_heading("MEMBER 5 — Trinath Gurrapusala")
add_heading("Topic: ML Model, Results & Conclusion  |  Slides: 11–12  |  Time: 4 minutes", level=2)
add_divider()

add_para('"Thank you Emmanuel. My name is Trinath Gurrapusala and I will present our machine learning model and the overall results of this project."')
add_note("*(Click to Slide 11)*")
add_para('"One of the most powerful features of our system is the AI model that predicts which patients will be readmitted to hospital within 30 days of discharge."')
add_para('"Early readmission is one of the biggest problems in healthcare — it means the patient did not fully recover, and it costs the hospital significant resources. If we can predict who is likely to come back — we can intervene early and prevent it."')
add_para('"We used a Random Forest Classifier — a machine learning algorithm that builds hundreds of decision trees and combines their results to make a prediction. It is widely used in medical AI because it handles mixed data types well and is easy to interpret."')
add_para('"We trained it on these patient features:"')
add_bullet("Age and gender")
add_bullet("Diagnosis code")
add_bullet("Which department they were admitted to")
add_bullet("Type of admission — emergency or planned")
add_bullet("Length of stay in days")
add_bullet("Number of chronic conditions")
add_bullet("Average vital signs recorded during their stay")
add_note("*(Open chart 06_ml_model.png)*")
add_para('"This chart shows two important outputs from our model."')
add_para('"On the left is the Feature Importance chart — which factors most strongly predict readmission. Length of stay is the biggest predictor, followed by age and total cost. This makes complete clinical sense — a longer stay usually indicates a more serious condition."')
add_para('"On the right is the Confusion Matrix — showing how accurately our model predicted readmissions on data it had never seen before."')
add_note("*(Click to Slide 12)*")
add_para('"Our model achieved a ROC-AUC score of 0.751. A score of 0.5 means the model is just guessing randomly. A score of 1.0 means perfect prediction. In medical AI, anything above 0.7 is considered clinically useful. Our score of 0.751 means the model can meaningfully help doctors identify at-risk patients."')
add_para('"Now let me summarize the complete results of our entire project:"')

# Results table
rt = doc.add_table(rows=1, cols=2)
rt.style = 'Table Grid'
rt.columns[0].width = Inches(3.5)
rt.columns[1].width = Inches(2.0)
add_table_row(rt, "Metric", "Result", header=True)
results = [
    ("Patients processed", "500"),
    ("Admissions analyzed", "1,200"),
    ("IoT readings processed", "5,000"),
    ("Overall readmission rate detected", "11.1%"),
    ("IoT anomalies detected", "5.3%"),
    ("High-risk patients flagged", "36.2%"),
    ("AI model accuracy (ROC-AUC)", "0.751 / 1.0"),
    ("Total AWS infrastructure cost", "< $0.20"),
]
for metric, result in results:
    add_table_row(rt, metric, result)

add_para("")
add_para('"To conclude —"')
add_para('"This project proves that a hospital can build a fully automated, serverless, AI-powered data analytics system on AWS — processing thousands of patient records and IoT readings, running complex analytics, and predicting patient risk — all for less than 20 cents."')
add_para('"In a real hospital deployment, this system would:"')
add_bullet("Run automatically every single day without any human intervention")
add_bullet("Flag high-risk patients every morning before doctors begin their ward rounds")
add_bullet("Alert nurses in real time the moment a vital sign reading becomes abnormal")
add_bullet("Give managers instant visibility into department performance and costs")
add_para('"We deployed the complete infrastructure using a single CloudFormation command. The pipeline runs end to end without manual work. And the insights it produces could genuinely help hospitals make better, faster, life-saving decisions."')
add_para('"We believe this is exactly the kind of system the healthcare industry needs — turning mountains of raw data into actionable intelligence."')
add_para('"Thank you very much for listening. We are happy to answer any questions you may have."', bold=True)

doc.add_page_break()

# ════════════════════════════════════════════════════════════════════════════
# SUMMARY PAGE
# ════════════════════════════════════════════════════════════════════════════
add_heading("PRESENTATION SUMMARY")
add_divider()

st = doc.add_table(rows=1, cols=4)
st.style = 'Table Grid'
st.columns[0].width = Inches(0.3)
st.columns[1].width = Inches(2.2)
st.columns[2].width = Inches(2.5)
st.columns[3].width = Inches(0.8)
add_table_row(st, "#", "Member", "Topic", "Time")
# mark header manually
for cell in st.rows[0].cells:
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  '028090')
    tcPr.append(shd)
    for p in cell.paragraphs:
        for r in p.runs:
            r.font.color.rgb = RGBColor(0xFF,0xFF,0xFF)
            r.font.bold = True

summary_rows = [
    ("1", "Gopichandu Pallapu",    "Introduction & Problem Statement", "3 min"),
    ("2", "Rishi Varma Budime",     "Architecture & AWS Services",      "4 min"),
    ("3", "Manikanta Amareswarapu", "Data Pipeline & ETL Demo",         "4 min"),
    ("4", "Emmanuel Nischay Gapti", "Dashboard & Live Athena Demo",     "4 min"),
    ("5", "Trinath Gurrapusala",    "ML Model, Results & Conclusion",   "4 min"),
    ("",  "TOTAL",                  "",                                  "~20 min"),
]
for row in summary_rows:
    r = st.add_row()
    for i, (cell, text) in enumerate(zip(r.cells, row)):
        cell.text = text
        for p in cell.paragraphs:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if i != 1 else WD_ALIGN_PARAGRAPH.LEFT
            for run in p.runs:
                run.font.size = Pt(10)
                run.font.name = "Calibri"
                run.font.bold = (row[1] == "TOTAL")
                run.font.color.rgb = RGBColor(0x02,0x80,0x90) if row[1]=="TOTAL" else RGBColor(0x1A,0x23,0x40)

add_heading("Presentation Tips", level=2)
tips = [
    ("Gopichandu",  "Speak slowly at the start — make the audience feel the problem before revealing the solution"),
    ("Rishi",       "Point to the architecture diagram as you name each service — do not just read from the slides"),
    ("Manikanta",   "Switch to the browser early — showing live AWS console makes a very strong impression"),
    ("Emmanuel",    "Type the Athena query live, do not paste it — it shows confidence and technical knowledge"),
    ("Trinath",     "End with energy and confidence — the conclusion is the last thing the audience remembers"),
]
for name, tip in tips:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r1 = p.add_run(f"{name}: ")
    r1.font.bold = True; r1.font.size = Pt(10); r1.font.name = "Calibri"
    r1.font.color.rgb = RGBColor(0x02,0x80,0x90)
    r2 = p.add_run(tip)
    r2.font.size = Pt(10); r2.font.name = "Calibri"
    r2.font.color.rgb = RGBColor(0x1A,0x23,0x40)

doc.save(OUT)
print(f"Done! Saved: {OUT.split(chr(92))[-1]}  ({os.path.getsize(OUT)//1024} KB)")
