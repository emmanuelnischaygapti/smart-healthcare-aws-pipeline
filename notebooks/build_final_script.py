from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUTPUT = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project\Presentation_Script_FINAL.docx"

TEAL   = RGBColor(0x02, 0x80, 0x90); TEAL_T   = (0x02, 0x80, 0x90)
NAVY   = RGBColor(0x1A, 0x23, 0x40)
ORANGE = RGBColor(0xE4, 0x79, 0x11); ORANGE_T = (0xE4, 0x79, 0x11)
GREEN  = RGBColor(0x2E, 0x7D, 0x32); GREEN_T  = (0x2E, 0x7D, 0x32)
PURPLE = RGBColor(0x6A, 0x1B, 0x9A); PURPLE_T = (0x6A, 0x1B, 0x9A)
RED    = RGBColor(0xC6, 0x28, 0x28); RED_T    = (0xC6, 0x28, 0x28)
GRAY   = RGBColor(0x77, 0x77, 0x77)
BLACK  = RGBColor(0x22, 0x22, 0x22)

doc = Document()
for sec in doc.sections:
    sec.top_margin    = Cm(2)
    sec.bottom_margin = Cm(2)
    sec.left_margin   = Cm(2.5)
    sec.right_margin  = Cm(2.5)

def p(text, bold=False, size=12, color=None, italic=False,
      align=WD_ALIGN_PARAGRAPH.LEFT, sb=0, sa=5):
    para = doc.add_paragraph()
    para.alignment = align
    para.paragraph_format.space_before = Pt(sb)
    para.paragraph_format.space_after  = Pt(sa)
    run = para.add_run(text)
    run.bold = bold; run.italic = italic
    run.font.size = Pt(size)
    if color: run.font.color.rgb = color
    return para

def divider(t):
    para = doc.add_paragraph()
    para.paragraph_format.space_before = Pt(8)
    para.paragraph_format.space_after  = Pt(8)
    pPr = para._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bot  = OxmlElement('w:bottom')
    bot.set(qn('w:val'),   'single')
    bot.set(qn('w:sz'),    '6')
    bot.set(qn('w:space'), '1')
    bot.set(qn('w:color'), f'{t[0]:02X}{t[1]:02X}{t[2]:02X}')
    pBdr.append(bot); pPr.append(pBdr)

def member(n, name, slides, mins, color, ct):
    p(f"MEMBER {n}: {name}  |  Slides {slides}  |  ~{mins} min",
      bold=True, size=13, color=color, sb=16, sa=2)
    divider(ct)

def slide(title, color):
    p(title, bold=True, size=11, color=color, sb=10, sa=2)

def say(text):
    p(text, size=11, color=BLACK, sb=2, sa=4)

def note(text):
    p(f"[{text}]", size=10, color=GRAY, italic=True, sb=1, sa=3)

# ══════════════ TITLE ══════════════
p("PRESENTATION SCRIPT — 10 MINUTES", bold=True, size=18, color=NAVY,
  align=WD_ALIGN_PARAGRAPH.CENTER, sb=10, sa=3)
p("Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare",
  bold=True, size=13, color=TEAL, align=WD_ALIGN_PARAGRAPH.CENTER, sa=3)
p("EPITA S3 Final Project 2026  |  5 Members  |  2 minutes each",
  size=10, color=GRAY, italic=True, align=WD_ALIGN_PARAGRAPH.CENTER, sa=8)
divider(TEAL_T)

# ══════════════ MEMBER 1 ══════════════
member(1, "MEMBER 1", "1–4", 2, TEAL, TEAL_T)

slide("Slide 1 — Title + Slide 2 — Team", TEAL)
say("Good morning. Our project is Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare. The goal is to take raw hospital data — patient admissions, lab results, and IoT sensor readings — and build a fully automated AWS pipeline that cleans, transforms, and turns that data into real insights. Every service you will see today is actually deployed and running on AWS.")
note("Click to slide 3")

slide("Slide 3 — Problem Statement", TEAL)
say("Hospitals face three problems: data is fragmented across disconnected systems, there is no real-time visibility into patient vitals, and there is no tool to predict which patients are at risk of being readmitted within 30 days. Our pipeline solves all three.")
note("Click to slide 4")

slide("Slide 4 — Architecture Overview", TEAL)
say("This is our full architecture. It follows the Medallion pattern — three S3 storage layers called Bronze, Silver, and Gold. Raw data lands in Bronze, gets cleaned into Silver, and gets aggregated into analytics-ready Gold tables. On top we have Athena for SQL, QuickSight for dashboards, and SageMaker for machine learning. Member 2 will now explain ingestion and ETL.")
divider(TEAL_T)

# ══════════════ MEMBER 2 ══════════════
member(2, "MEMBER 2", "5–8", 2, ORANGE, ORANGE_T)

slide("Slide 5 — Data Source", ORANGE)
say("Our data is synthetic — we generated 500 patients, 1,200 admissions, and 5,000 IoT sensor readings using Python. We use synthetic data because real patient data is protected by GDPR and HIPAA. The patterns are based on real epidemiological distributions, so the results are statistically meaningful.")
note("Click to slide 6")

slide("Slide 6 — Data Ingestion", ORANGE)
say("For batch data like admissions CSVs, an AWS Lambda function triggers on S3 upload and drops files into the Bronze zone. For real-time IoT streaming — heart rate, blood pressure, oxygen readings — we use Amazon Kinesis Data Firehose, which buffers and delivers the stream directly to Bronze with automatic scaling.")
note("Click to slide 7")

slide("Slide 7 — Glue ETL Jobs", ORANGE)
say("We have two AWS Glue PySpark jobs. Job 1 takes Bronze data, removes duplicates, standardises formats, fills nulls, and converts everything to Parquet format — writing to Silver. Job 2 reads Silver and creates aggregated Gold tables: readmission rates, average length of stay, IoT anomaly counts, cost per department.")
note("Click to slide 8")

slide("Slide 8 — Orchestration", ORANGE)
say("The whole pipeline is automated. CloudWatch Events fires every morning at 07:00 UTC, triggering a Lambda that starts Glue Job 1. When Job 1 finishes it chains to Job 2. After both jobs, Glue Crawlers scan the new Parquet files and register their schemas in the Glue Data Catalog, which is what allows Athena to query them. Member 3 will now cover analytics.")
divider(ORANGE_T)

# ══════════════ MEMBER 3 ══════════════
member(3, "MEMBER 3", "9–13", 2, GREEN, GREEN_T)

slide("Slide 9 — S3 Medallion Storage", GREEN)
say("Our S3 bucket has three zones. Bronze is raw and untouched — our recovery point. Silver is clean Parquet. Gold is pre-aggregated and analytics-ready. The three-layer design means if we find a bug in the transformation, we can reprocess from Bronze without losing any data.")
note("Click to slide 10")

slide("Slide 10 — Amazon Athena", GREEN)
say("We query Gold data using Amazon Athena — a serverless SQL engine. No servers, no database setup. We wrote 10 SQL queries answering questions like: which department has the highest readmission rate, what time do IoT anomalies peak, what is cost per chronic condition. Because data is Parquet, Athena scans only the columns it needs — up to 90 percent cheaper than querying CSV.")
note("Click to slides 11–13")

slide("Slides 11–13 — QuickSight Dashboard", GREEN)
say("On top of Athena we built an 8-chart QuickSight dashboard in Direct Query mode — every chart queries live S3 data in real time. Key charts: monthly admission trends, readmission rate by department, age distribution, length of stay by admission type, IoT anomaly rate, cost by department, top chronic conditions, and waiting time by hour. Overall KPIs: readmission rate 11.1%, high-risk patients 36.2%, IoT anomaly rate 5.3%. Member 4 will cover machine learning.")
divider(GREEN_T)

# ══════════════ MEMBER 4 ══════════════
member(4, "MEMBER 4", "14–17", 2, PURPLE, PURPLE_T)

slide("Slide 14 — Why ML?", PURPLE)
say("The dashboard tells us what happened. Machine learning tells us what will happen. We trained a model on SageMaker to predict: will this patient be readmitted within 30 days? 30-day readmissions cost hospitals billions every year. If we can flag high-risk patients before discharge, clinical teams can intervene with follow-up care.")
note("Click to slide 15")

slide("Slide 15 — SageMaker Setup", PURPLE)
say("We ran ML on AWS using Amazon SageMaker on a ml.t2.medium notebook — Free Tier eligible. The notebook reads admissions data directly from our Bronze S3 bucket using boto3, the AWS Python SDK. No data leaves AWS — the whole workflow runs in the cloud.")
note("Click to slide 16")

slide("Slide 16 — Random Forest Model", PURPLE)
say("We used a Random Forest Classifier — an ensemble of decision trees that votes on predictions. It handles class imbalance well, which matters here because only 11 percent of patients are actually readmitted. Features used: age, chronic conditions count, length of stay, waiting time, cost, department, admission type, and gender. 80-20 train-test split on 1,200 records.")
note("Click to slide 17")

slide("Slide 17 — Results and Feature Importance", PURPLE)
say("Our model achieved a ROC-AUC of 0.737. This means if you randomly pick one readmitted patient and one non-readmitted patient, the model correctly ranks the readmitted one as higher risk 73.7 percent of the time. The most important predictor was number of chronic conditions at 45%, followed by age and length of stay. Member 5 will now conclude.")
divider(PURPLE_T)

# ══════════════ MEMBER 5 ══════════════
member(5, "MEMBER 5", "18–20", 2, RED, RED_T)

slide("Slide 18 — Results Summary", RED)
say("To summarise: we built a complete end-to-end cloud data pipeline on AWS Free Tier. Readmission rate 11.1%, high-risk patients 36.2%, IoT anomaly rate 5.3%, ML ROC-AUC 0.737. The entire infrastructure is defined as code and can be redeployed in under five minutes.")
note("Click to slide 19")

slide("Slide 19 — Limitations", RED)
say("Three honest limitations: first, our data is synthetic — production would need HIPAA-compliant real patient data. Second, the ML model was trained on 1,200 records; clinical models typically need tens of thousands. Third, we ingest IoT data but do not yet send real-time alerts when vitals go critical — that is the most important next step.")
note("Click to slide 20")

slide("Slide 20 — Conclusion", RED)
say("This project shows a scalable, fully automated healthcare data platform can be built on AWS with no servers, no databases to manage, and zero cost on Free Tier. The architecture we used — Medallion storage, serverless ETL, SQL analytics, and managed ML — is the same pattern used by real healthcare companies like Cerner and Epic in production. Thank you, and we are happy to take questions.")
note("Open Q&A")
divider(RED_T)

# ══════════════ Q&A ══════════════
p("QUICK Q&A ANSWERS", bold=True, size=13, color=NAVY, sb=14, sa=4)

for q, a in [
    ("Why synthetic data?",
     "Real patient data is GDPR/HIPAA protected. Synthetic lets us build legally; distributions match real epidemiology."),
    ("Why Athena not Redshift?",
     "Athena is serverless — zero cost when idle, pay per query. Better fit for sporadic analytics. Project spec says Athena OR Redshift."),
    ("Why Random Forest not neural network?",
     "1,200 records is too small for a neural network — it would overfit. Random Forest is the standard for tabular clinical data at this scale."),
    ("What does ROC-AUC 0.737 mean?",
     "Model correctly ranks a readmitted patient as higher risk than non-readmitted 73.7% of the time. Solid baseline; needs more data to reach clinical threshold of 0.85+."),
    ("Where is the architecture diagram from?",
     "Designed in draw.io using the official AWS Architecture Icons 2023 library — same icons used in AWS official docs."),
    ("Is this actually Free Tier?",
     "Yes. S3, Lambda, Glue, Athena, SageMaker ml.t2.medium all Free Tier eligible. QuickSight 30-day free trial. Total cost: zero."),
]:
    p(f"Q: {q}", bold=True, size=11, color=NAVY, sb=8, sa=1)
    p(a, size=11, color=BLACK, sb=1, sa=4)

doc.save(OUTPUT)
print(f"Saved: {OUTPUT}")
