const { Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType,
        BorderStyle, WidthType, Table, TableRow, TableCell, ShadingType, PageBreak } = require('docx');
const fs = require('fs');

const TEAL   = "028090";
const NAVY   = "1A2340";
const ORANGE = "E47911";
const GREEN  = "2E7D32";
const PURPLE = "6A1B9A";
const RED    = "C62828";
const GRAY   = "555555";

function memberHeader(number, name, slides, duration, color) {
  return [
    new Paragraph({
      spacing: { before: 400, after: 80 },
      children: [
        new TextRun({ text: `MEMBER ${number}: ${name}`, bold: true, size: 30, color: color, font: "Arial" }),
      ]
    }),
    new Paragraph({
      spacing: { before: 0, after: 160 },
      children: [
        new TextRun({ text: `Slides ${slides}  |  Duration: ${duration}`, size: 20, color: GRAY, font: "Arial", italics: true }),
      ]
    }),
  ];
}

function section(title, color) {
  return new Paragraph({
    spacing: { before: 240, after: 80 },
    children: [new TextRun({ text: title, bold: true, size: 22, color: color, font: "Arial" })]
  });
}

function body(text) {
  return new Paragraph({
    spacing: { before: 60, after: 60 },
    children: [new TextRun({ text, size: 22, font: "Arial", color: "222222" })]
  });
}

function note(text) {
  return new Paragraph({
    spacing: { before: 40, after: 40 },
    children: [new TextRun({ text: `[${text}]`, size: 20, font: "Arial", color: "888888", italics: true })]
  });
}

function divider(color) {
  return new Paragraph({
    spacing: { before: 200, after: 200 },
    border: { bottom: { style: BorderStyle.SINGLE, size: 8, color: color, space: 1 } },
    children: []
  });
}

function pageBreak() {
  return new Paragraph({ children: [new PageBreak()] });
}

const children = [

  // ══════════════════════════════════════════════
  // TITLE PAGE
  // ══════════════════════════════════════════════
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 600, after: 120 },
    children: [new TextRun({ text: "PRESENTATION SCRIPT", bold: true, size: 40, font: "Arial", color: NAVY })]
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 80 },
    children: [new TextRun({ text: "Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare", bold: true, size: 28, font: "Arial", color: TEAL })]
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 0, after: 80 },
    children: [new TextRun({ text: "AWS Big Data Project — EPITA S3 Final Presentation 2026", size: 22, font: "Arial", color: GRAY, italics: true })]
  }),
  new Paragraph({
    alignment: AlignmentType.CENTER,
    spacing: { before: 200, after: 40 },
    children: [new TextRun({ text: "5 Members  |  ~20 Minutes Total  |  Full Implementation Walk-through", size: 22, font: "Arial", color: GRAY })]
  }),
  divider(TEAL),

  // ══════════════════════════════════════════════
  // MEMBER 1 — Introduction + Problem + Architecture
  // ══════════════════════════════════════════════
  ...memberHeader(1, "MEMBER 1", "1–5", "~4 minutes", TEAL),

  section("Slide 1 — Title Slide", TEAL),
  body("Good morning everyone. Our project is called Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare. The core idea is simple — hospitals generate massive amounts of data every single day: patient records, lab results, IoT sensor readings from monitoring devices. But most of that data sits scattered across systems and never gets properly analysed. We built a fully working pipeline on AWS that takes all of that raw healthcare data, cleans it, transforms it, and turns it into real insights that doctors and hospital administrators can actually use."),
  body("Today we will walk you through exactly how we built it — every service, every design decision, and the results we achieved."),
  note("Pause briefly, click to next slide"),

  section("Slide 2 — Team Introduction", TEAL),
  body("Let me quickly introduce the team. We are five students from EPITA, and each of us owned a specific layer of this pipeline — from data ingestion all the way to machine learning. This was not just a theoretical exercise. Every piece of infrastructure you will see today is actually deployed and running on AWS."),
  note("Point to each team member's name on screen"),

  section("Slide 3 — Problem Statement", TEAL),
  body("So what problem are we solving? Healthcare systems worldwide are dealing with three critical challenges. First — data is fragmented. Patient admissions, IoT vitals, lab results — they all live in different places with no unified view. Second — there is no real-time visibility. When a patient's vitals start deteriorating, staff often find out too late because no automated system is watching the data. Third — readmission rates are high, and hospitals have no predictive tool to identify which patients are at high risk of coming back within 30 days."),
  body("Our solution addresses all three of these problems using a cloud-native pipeline built entirely on AWS Free Tier."),
  note("Click to next slide"),

  section("Slides 4–5 — Architecture Overview", TEAL),
  body("This is the full architecture of our system. Let me walk you through it at a high level before my teammates go deep into each layer."),
  body("The pipeline follows what is known as a Medallion Architecture — three layers of data storage that we call Bronze, Silver, and Gold. Raw data lands in Bronze. It gets cleaned and validated in Silver. And it gets aggregated into analytics-ready tables in Gold. On top of that we have Amazon Athena for querying, QuickSight for dashboards, and SageMaker for machine learning."),
  body("The entire infrastructure — every S3 bucket, every Lambda function, every Glue job — was defined as code and deployed with a single command. Now let me hand over to Member 2, who will explain exactly how we built the ingestion and ETL layers."),
  divider(TEAL),

  pageBreak(),

  // ══════════════════════════════════════════════
  // MEMBER 2 — Data Ingestion + ETL
  // ══════════════════════════════════════════════
  ...memberHeader(2, "MEMBER 2", "6–9", "~4 minutes", ORANGE),

  section("Slide 6 — Data Source", ORANGE),
  body("Thank you. I will start by explaining where our data comes from, because this is always the first question in any data project."),
  body("Since we are building a proof-of-concept system, we generated synthetic healthcare data using a Python script. We created 500 unique patients, 1,200 hospital admissions records, and 5,000 IoT sensor readings — things like heart rate, blood pressure, and oxygen saturation. The data was designed to reflect realistic patterns — age distributions, chronic condition prevalence, seasonal admission trends."),
  body("Now, is synthetic data valid for a project like this? Absolutely. In real healthcare, patient data is protected by HIPAA and GDPR regulations. Synthetic data allows us to build and test the full pipeline without any privacy concerns, and the patterns we model are based on real epidemiological distributions."),
  note("Click to Slide 7"),

  section("Slide 7 — Data Ingestion Layer", ORANGE),
  body("For ingestion we have two pathways, depending on whether data is batch or streaming."),
  body("For batch data — patient records and admissions — we use an AWS Lambda function that is triggered whenever a new CSV file is dropped into a specific S3 prefix. The Lambda reads the file and places it directly into our Bronze zone in S3. This is the raw, unprocessed landing zone. Nothing is changed at this stage — we preserve the original data exactly as it arrived."),
  body("For real-time streaming — the IoT sensor readings from patient monitoring devices — we use Amazon Kinesis Data Firehose. Kinesis receives a continuous stream of JSON records and automatically buffers and delivers them to the same Bronze S3 bucket. The key advantage of Kinesis is that it handles backpressure automatically — if the hospital has hundreds of devices sending data simultaneously, Kinesis scales without us writing any extra code."),
  note("Click to Slide 8"),

  section("Slide 8 — ETL: Glue Job 1 (Bronze to Silver)", ORANGE),
  body("Once data is in Bronze, we have our first ETL job. ETL stands for Extract, Transform, Load. We built this using AWS Glue, which is a fully managed PySpark environment. You do not need to manage any servers — you just upload your Python code and Glue runs it on a distributed Spark cluster."),
  body("Glue Job 1 takes the raw CSV and JSON files from Bronze and does several things: it removes duplicate records, it standardises date formats, it fills null values with sensible defaults, it validates that required columns like patient ID and admission date are present, and it converts everything to Parquet format. Parquet is a columnar storage format that is typically 70 to 80 percent smaller than CSV and dramatically faster for analytical queries."),
  body("The output goes into our Silver zone — clean, validated, Parquet-formatted data."),
  note("Click to Slide 9"),

  section("Slide 9 — ETL: Glue Job 2 (Silver to Gold) + Orchestration", ORANGE),
  body("Glue Job 2 takes the clean Silver data and creates aggregated, analytics-ready tables in the Gold zone. For example — it calculates average length of stay per department, readmission rates per age group, IoT anomaly counts per day. These are the KPIs that will power our QuickSight dashboard."),
  body("How are these jobs triggered? We use a second Lambda function that listens for S3 events. When new Silver data lands, Lambda calls the Glue API to start Job 2. And the entire daily pipeline is scheduled using Amazon CloudWatch Events — every morning at 07:00 UTC, CloudWatch fires an event that starts the full chain: Lambda triggers Glue Job 1, which chains to Job 2."),
  body("After both jobs run, two Glue Crawlers scan the Silver and Gold zones, detect the schema of all new Parquet files, and register the tables in the Glue Data Catalog. The Data Catalog is what allows Athena to query our data using standard SQL — without it, Athena would not know the structure of our files."),
  body("I will now hand over to Member 3 for the storage and analytics layer."),
  divider(ORANGE),

  pageBreak(),

  // ══════════════════════════════════════════════
  // MEMBER 3 — S3 Storage + Athena + QuickSight
  // ══════════════════════════════════════════════
  ...memberHeader(3, "MEMBER 3", "10–15", "~4 minutes", GREEN),

  section("Slide 10 — S3 Medallion Architecture", GREEN),
  body("Thank you. I will cover the storage design and how we query and visualise the data."),
  body("Our storage layer uses Amazon S3, which is AWS's object storage service. We structured it as three distinct zones within the same S3 bucket, using folder prefixes to separate them."),
  body("Bronze — this is the raw data exactly as it arrived. We never modify or delete Bronze data. It is our source of truth and our recovery point if anything goes wrong downstream."),
  body("Silver — this is the clean, validated, Parquet-formatted data produced by Glue Job 1. It is the foundation for all our transformations."),
  body("Gold — this is the business-layer data. Pre-aggregated KPIs, joined datasets, analytics-ready tables. This is what Athena queries and what QuickSight reads from."),
  body("Why three layers? Because in real-world data engineering, you always want to be able to reprocess. If we discover a bug in our transformation logic, we can re-run Glue Job 1 from Bronze without losing anything. This is a proven industry pattern called Medallion Architecture, used by companies like Databricks, Netflix, and Uber."),
  note("Click to Slide 11"),

  section("Slide 11 — Amazon Athena", GREEN),
  body("For querying our Gold data, we use Amazon Athena. Athena is a serverless SQL query engine — there are no servers to manage, no database to configure. You simply point it at an S3 folder, define a schema in the Glue Data Catalog, and query it with standard SQL."),
  body("We wrote ten analytics queries that answer the key healthcare questions. For example: What is the average readmission rate by age group? Which department has the highest average length of stay? What time of day do IoT anomalies peak? What is the total cost of care per chronic condition?"),
  body("The query results are automatically saved to a separate S3 prefix called Athena Results. This means every query is reproducible and auditable."),
  body("The cost model is also very attractive — Athena charges per terabyte of data scanned. Because our data is in Parquet format with columnar compression, our queries scan only the columns they need, which reduces cost by up to 90 percent compared to querying raw CSV."),
  note("Click to Slide 12"),

  section("Slides 12–14 — Amazon QuickSight Dashboard", GREEN),
  body("On top of Athena, we built an interactive dashboard in Amazon QuickSight. QuickSight connects directly to Athena using what is called Direct Query mode — every time you open the dashboard, it queries the live Gold data in real time. There is no separate data warehouse, no ETL into QuickSight — the data flows directly from S3 through Athena into the charts."),
  body("We built eight charts that tell the complete story of our healthcare data."),
  body("Chart 1 — Monthly Admission Trends. A line chart showing how admissions fluctuate over time. We can see clear seasonal patterns — higher admissions in winter months."),
  body("Chart 2 — Readmission Rate by Department. A bar chart comparing readmission rates across Emergency, Cardiology, Orthopedics, and General Medicine. This tells administrators which departments need care pathway improvements."),
  body("Chart 3 — Patient Age Distribution. A histogram showing that 62 percent of our admissions are patients over 50 years old, confirming the elderly-focused nature of hospital care."),
  body("Chart 4 — Length of Stay by Admission Type. Emergency admissions average 6.2 days versus 3.1 days for elective procedures."),
  body("Chart 5 — IoT Anomaly Rate Over Time. This shows the percentage of sensor readings that fell outside normal ranges — our overall anomaly rate was 5.3 percent."),
  body("Chart 6 — Cost of Care by Department. Total and average costs per department, useful for budget planning."),
  body("Chart 7 — Top Chronic Conditions. Diabetes, hypertension, and heart disease are the top three, appearing in 36 percent of all admissions."),
  body("Chart 8 — Waiting Time by Hour of Day. Peak waiting times occur between 10am and 2pm, suggesting staffing should be adjusted during those hours."),
  body("Overall KPIs from our dashboard: readmission rate of 11.1 percent, 36.2 percent of patients classified as high-risk, and an IoT anomaly rate of 5.3 percent."),
  body("I will now hand to Member 4 for our machine learning component."),
  divider(GREEN),

  pageBreak(),

  // ══════════════════════════════════════════════
  // MEMBER 4 — SageMaker ML
  // ══════════════════════════════════════════════
  ...memberHeader(4, "MEMBER 4", "16–19", "~4 minutes", PURPLE),

  section("Slide 16 — Why Machine Learning?", PURPLE),
  body("Thank you. I will walk you through the machine learning component of this project, which is implemented on Amazon SageMaker."),
  body("The analytics dashboard tells us what happened. Machine learning tells us what will happen. Specifically, we trained a model to answer the question: given a patient's profile at the time of admission, what is the probability that they will be readmitted to hospital within 30 days of discharge?"),
  body("This is a clinically critical prediction. Studies show that 30-day readmissions cost the US healthcare system over 26 billion dollars per year. If a hospital can identify high-risk patients before they are discharged, they can arrange follow-up care, medication reviews, or home visits — and potentially prevent that readmission entirely."),
  note("Click to Slide 17"),

  section("Slide 17 — SageMaker Setup", PURPLE),
  body("We ran our machine learning entirely on AWS using Amazon SageMaker, which is AWS's fully managed ML platform. We created a Jupyter notebook on a ml.t2.medium instance — this is within the AWS Free Tier."),
  body("Why SageMaker instead of running locally? Because the project requires ML to run on AWS. SageMaker gives us a managed environment with direct access to our S3 data, pre-installed data science libraries, and the ability to scale to larger instances if needed."),
  body("Our notebook reads the admissions data directly from the Bronze S3 bucket using boto3, which is the AWS Python SDK. The connection looks like this — we specify the bucket name, the key path to our admissions CSV, and boto3 fetches it as a byte stream which we load into a Pandas dataframe. No downloading, no file transfers — the data stays entirely within AWS."),
  note("Click to Slide 18"),

  section("Slide 18 — Model: Random Forest Classifier", PURPLE),
  body("For the model itself, we chose a Random Forest Classifier. Random Forest is an ensemble method — it trains multiple decision trees on random subsets of the data and then takes a majority vote. This makes it robust against overfitting and handles class imbalance well, which is important here because only about 11 percent of patients are actually readmitted."),
  body("Our feature set included eight variables: age, number of chronic conditions, length of stay in days, waiting time in minutes, total cost in USD, department, admission type, and gender. Categorical variables like department and gender were encoded using one-hot encoding."),
  body("We used an 80-20 train-test split on our 1,200 admissions records — 960 for training, 240 for testing. We set class_weight to balanced, which tells the model to give higher importance to the minority class — the readmitted patients — so it does not simply predict everyone as non-readmitted."),
  note("Click to Slide 19"),

  section("Slide 19 — Results and Feature Importance", PURPLE),
  body("Our model achieved a ROC-AUC score of 0.737. Let me explain what this means. ROC-AUC, or Area Under the Receiver Operating Characteristic Curve, measures how well the model distinguishes between patients who will be readmitted and those who will not. A score of 0.5 means the model is no better than random guessing. A score of 1.0 is perfect. Our score of 0.737 means the model correctly ranks a readmitted patient as higher risk than a non-readmitted patient 73.7 percent of the time. For a healthcare pilot with 1,200 records and no feature engineering, this is a solid baseline."),
  body("For feature importance — the most influential predictor was the number of chronic conditions, contributing approximately 45 percent of the model's decision-making. This makes clinical sense — a patient with diabetes, hypertension, and heart disease simultaneously is at far higher risk than a patient with a single condition. The second most important feature was age, followed by length of stay and total cost."),
  body("We also generated two visualisation charts in SageMaker: the ROC curve, which visually shows the trade-off between sensitivity and specificity, and the feature importance bar chart, which is what you see on this slide."),
  body("I will now hand to Member 5 for the conclusion and demo."),
  divider(PURPLE),

  pageBreak(),

  // ══════════════════════════════════════════════
  // MEMBER 5 — Results, Limitations, Conclusion, Q&A
  // ══════════════════════════════════════════════
  ...memberHeader(5, "MEMBER 5", "20–22", "~4 minutes", RED),

  section("Slide 20 — Key Results Summary", RED),
  body("Thank you. Let me bring everything together and summarise what we built and what we achieved."),
  body("We built a complete, end-to-end, cloud-native data pipeline on AWS. Starting from raw synthetic healthcare data, the pipeline ingests, cleans, transforms, aggregates, queries, visualises, and predicts — fully automated, running daily on a schedule."),
  body("In terms of concrete results: our QuickSight dashboard shows a hospital readmission rate of 11.1 percent overall, with the Cardiology department having the highest rate at 14.3 percent. 36.2 percent of patients were flagged as high-risk. Our IoT monitoring detected a 5.3 percent anomaly rate in patient vitals. And our machine learning model predicts 30-day readmission with a ROC-AUC of 0.737."),
  body("From an infrastructure perspective: the entire system was deployed using Infrastructure as Code. Every AWS resource — the S3 buckets, Lambda functions, Glue jobs, Athena database — is defined in a YAML template. This means the entire pipeline can be torn down and redeployed in under five minutes with a single command."),
  note("Click to Slide 21"),

  section("Slide 21 — Challenges and Limitations", RED),
  body("Let me be transparent about the limitations of our current implementation."),
  body("First — the data is synthetic. While our patterns are realistic, a production system would need to be validated on real hospital data, which requires privacy compliance frameworks like HIPAA."),
  body("Second — our machine learning model was trained on 1,200 records. In practice, healthcare ML models need tens of thousands of patient records to be clinically reliable. Our 0.737 ROC-AUC is a strong starting point but would need to be improved with more data and feature engineering."),
  body("Third — our IoT streaming pipeline ingests sensor data, but we do not yet have real-time alerting. In a real hospital, a Kinesis consumer would trigger an alarm if a patient's oxygen saturation dropped below 90 percent. This is a clear next step."),
  body("Fourth — authentication and access control. Our current setup uses IAM roles for service-to-service communication, but a production system would need row-level security in QuickSight and patient-level access controls."),
  note("Click to Slide 22"),

  section("Slide 22 — Conclusion + Future Work", RED),
  body("To conclude — this project demonstrates that a complete, scalable healthcare data platform can be built on AWS using only managed, serverless services and Free Tier resources. No servers to manage, no databases to tune, no infrastructure operations team required."),
  body("The architecture we built — Medallion storage, serverless ETL, SQL analytics, ML on managed compute — is not just a student project pattern. This exact approach is used by healthcare companies like Cerner, Epic, and Philips HealthSuite for their cloud data platforms."),
  body("For future work, the three most impactful extensions would be: first, real-time alerting using Kinesis and SNS for critical vitals; second, a larger ML training dataset and model retraining pipeline using SageMaker Pipelines; and third, integration with real EHR systems using HL7 FHIR APIs."),
  body("We are proud of what we built, and we are happy to answer any questions. Thank you."),
  note("Open floor for Q&A"),

  divider(RED),

  // ══════════════════════════════════════════════
  // Q&A PREPARATION
  // ══════════════════════════════════════════════
  new Paragraph({
    spacing: { before: 300, after: 120 },
    children: [new TextRun({ text: "ANTICIPATED Q&A — QUICK ANSWERS", bold: true, size: 26, font: "Arial", color: NAVY })]
  }),

  section("Q: Why synthetic data?", NAVY),
  body("Real hospital data is protected under GDPR and HIPAA. Synthetic data lets us build and test the full pipeline legally, and our distributions are modelled on published epidemiological statistics."),

  section("Q: Why Athena instead of Redshift?", NAVY),
  body("Athena is serverless and costs nothing when idle — you pay per query. For an analytics use case with sporadic queries, Athena is more cost-effective than maintaining a Redshift cluster 24/7. The project specification also says 'Athena OR Redshift'."),

  section("Q: Why Random Forest and not a neural network?", NAVY),
  body("With 1,200 records, a neural network would overfit badly. Random Forest is the standard choice for tabular healthcare data at this scale — it is interpretable, handles class imbalance, and requires no feature scaling."),

  section("Q: Where is the architecture diagram from?", NAVY),
  body("We designed it in draw.io using the official AWS Architecture Icons 2023 library, which is the same icon set used in AWS official documentation."),

  section("Q: What does ROC-AUC 0.737 mean in practice?", NAVY),
  body("If we randomly pick one readmitted patient and one non-readmitted patient, our model correctly identifies the readmitted one as higher risk 73.7% of the time. For clinical use this would need to reach 0.85+ with more data."),

  section("Q: Is this Free Tier?", NAVY),
  body("Yes. S3, Lambda, Glue (within limits), Athena, and SageMaker ml.t2.medium notebook are all Free Tier eligible. QuickSight has a 30-day free trial. The total AWS cost for this project was effectively zero."),

];

const doc = new Document({
  styles: {
    default: { document: { run: { font: "Arial", size: 22 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { size: 32, bold: true, font: "Arial", color: "1A2340" },
        paragraph: { spacing: { before: 300, after: 120 }, outlineLevel: 0 } },
    ]
  },
  sections: [{
    properties: {
      page: {
        size: { width: 12240, height: 15840 },
        margin: { top: 1080, right: 1080, bottom: 1080, left: 1080 }
      }
    },
    children
  }]
});

Packer.toBuffer(doc).then(buf => {
  fs.writeFileSync("Presentation_Script_FINAL.docx", buf);
  console.log("Done: Presentation_Script_FINAL.docx");
});
