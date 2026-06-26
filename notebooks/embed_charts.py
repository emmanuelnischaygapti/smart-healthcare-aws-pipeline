"""
Embeds the 8 dashboard charts into:
  1. PPTX – a new "Dashboard Output" slide (slide 9, replacing old text-based one)
  2. DOCX – a new "Dashboard Output" section with all 8 charts
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from docx import Document
from docx.shared import Inches as DI, Pt as DPt, RGBColor as DRC, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE   = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
CHARTS = os.path.join(BASE, "notebooks", "dashboard_output")
PPTX   = os.path.join(BASE, "Smart_Healthcare_Pipeline.pptx")
DOCX   = os.path.join(BASE, "Smart_Healthcare_Technical_Report.docx")

CHART_FILES = sorted([
    os.path.join(CHARTS, f) for f in os.listdir(CHARTS) if f.endswith('.png')
])

CHART_TITLES = {
    '01_dept_kpi.png':        'Department KPIs — Readmission Rate & Waiting Time',
    '02_monthly_trend.png':   'Monthly Admission & Readmission Trend',
    '03_iot_anomalies.png':   'IoT Anomaly Rate & Heart Rate Distribution',
    '04_cost_by_age.png':     'Average Cost & Length of Stay by Age Group',
    '05_vitals_analysis.png': 'Vital Signs Scatter & Top Devices by Anomaly Rate',
    '06_ml_model.png':        'ML Model — Feature Importance & Confusion Matrix (ROC-AUC = 0.751)',
    '07_risk_distribution.png':'Patient Risk Category Distribution',
    '08_bed_occupancy.png':   'Estimated Bed Occupancy by Department (Monthly)',
}

NAVY  = RGBColor(0x1A,0x23,0x40)
TEAL  = RGBColor(0x02,0x80,0x90)
WHITE = RGBColor(0xFF,0xFF,0xFF)

# ══════════════════════════════════════════════════════════════════════════
# 1. PPTX – add a new slide after slide 8 (ML) for dashboard
# ══════════════════════════════════════════════════════════════════════════
prs = Presentation(PPTX)
blank = prs.slide_layouts[6]

def add_chart_slide(prs, img_path, title_text, slide_num, total):
    s = prs.slides.add_slide(blank)
    s.background.fill.solid()
    s.background.fill.fore_color.rgb = RGBColor(0xF7,0xFA,0xFA)

    # badge
    badge = s.shapes.add_shape(1, Inches(0.4), Inches(0.15), Inches(2.5), Inches(0.3))
    badge.fill.solid(); badge.fill.fore_color.rgb = TEAL
    badge.line.fill.background()
    tb = badge.text_frame.paragraphs[0]; tb.alignment = 2
    r = tb.add_run(); r.text = f"DASHBOARD  {slide_num}/{total}"
    r.font.size = Pt(8); r.font.bold = True
    r.font.color.rgb = WHITE; r.font.name = "Calibri"

    # title
    tb2 = s.shapes.add_textbox(Inches(0.4), Inches(0.5), Inches(9.2), Inches(0.55))
    p = tb2.text_frame.paragraphs[0]
    run = p.add_run(); run.text = title_text
    run.font.size = Pt(16); run.font.bold = True
    run.font.color.rgb = NAVY; run.font.name = "Calibri"

    # image
    s.shapes.add_picture(img_path, Inches(0.3), Inches(1.1), Inches(9.4), Inches(4.3))

# Insert dashboard slides after slide 8 (index 8) — Dashboard slide was slide 9 (index 8)
# We'll replace the existing dashboard slide content
dash_slide = prs.slides[8]   # 0-indexed slide 9

# Clear existing shapes
sp_tree = dash_slide.shapes._spTree
for shape in list(dash_slide.shapes):
    sp_tree.remove(shape.element)

# Dark background title slide for dashboard section
dash_slide.background.fill.solid()
dash_slide.background.fill.fore_color.rgb = NAVY

badge = dash_slide.shapes.add_shape(1, Inches(0.4), Inches(0.15), Inches(2.5), Inches(0.3))
badge.fill.solid(); badge.fill.fore_color.rgb = TEAL
badge.line.fill.background()
tb = badge.text_frame.paragraphs[0]; tb.alignment = 2
r = tb.add_run(); r.text = "06 · DASHBOARD OUTPUT"
r.font.size = Pt(8); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = "Calibri"

title_box = dash_slide.shapes.add_textbox(Inches(0.4), Inches(0.55), Inches(9.2), Inches(0.65))
tf = title_box.text_frame.paragraphs[0]
run = tf.add_run(); run.text = "Dashboard & Key Visualizations"
run.font.size = Pt(22); run.font.bold = True; run.font.color.rgb = WHITE; run.font.name = "Calibri"

# 2x2 grid of first 4 charts on this slide
grid = [
    (CHART_FILES[0], Inches(0.3), Inches(1.2), Inches(4.8), Inches(2.1)),
    (CHART_FILES[1], Inches(5.2), Inches(1.2), Inches(4.8), Inches(2.1)),
    (CHART_FILES[6], Inches(0.3), Inches(3.4), Inches(4.8), Inches(2.1)),
    (CHART_FILES[2], Inches(5.2), Inches(3.4), Inches(4.8), Inches(2.1)),
]
for img, x, y, w, h in grid:
    dash_slide.shapes.add_picture(img, x, y, w, h)

# Add individual chart slides for remaining charts
n = len(CHART_FILES)
for i, cf in enumerate(CHART_FILES):
    fname = os.path.basename(cf)
    title = CHART_TITLES.get(fname, fname)
    add_chart_slide(prs, cf, title, i+1, n)

prs.save(PPTX)
print(f"PPTX updated — {n} charts added. Total slides: {len(prs.slides)}")

# ══════════════════════════════════════════════════════════════════════════
# 2. DOCX – add Dashboard Output section
# ══════════════════════════════════════════════════════════════════════════
doc = Document(DOCX)

# Find the "7. Conclusion" paragraph to insert before
insert_before_text = "7. Conclusion"
ref_el = None
for p in doc.paragraphs:
    if p.text.strip().startswith("7. Conclusion"):
        ref_el = p._element
        break

if ref_el is None:
    # fallback: append at end
    ref_el = doc.element.body[-1]

def insert_el_before(ref, new_el):
    ref.addprevious(new_el)

def make_heading_el(text, level_val="Heading1", color_hex="028090"):
    h = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    pSty = OxmlElement('w:pStyle'); pSty.set(qn('w:val'), level_val)
    pPr.append(pSty)
    h.append(pPr)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    col = OxmlElement('w:color'); col.set(qn('w:val'), color_hex)
    rPr.append(col)
    r.append(rPr)
    t = OxmlElement('w:t'); t.text = text
    r.append(t); h.append(r)
    return h

def make_caption_el(text):
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'), 'center')
    spc = OxmlElement('w:spacing'); spc.set(qn('w:after'), '80')
    pPr.append(jc); pPr.append(spc)
    p.append(pPr)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    i = OxmlElement('w:i')
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '18')
    col = OxmlElement('w:color'); col.set(qn('w:val'), '64748B')
    rPr.extend([i, sz, col])
    r.append(rPr)
    t = OxmlElement('w:t'); t.text = text
    r.append(t); p.append(r)
    return p

# Insert section heading
insert_el_before(ref_el, make_heading_el("6. Dashboard Output"))

# Insert key metrics summary box
metrics_p = OxmlElement('w:p')
metrics_pPr = OxmlElement('w:pPr')
metrics_spc = OxmlElement('w:spacing'); metrics_spc.set(qn('w:after'), '120')
metrics_pPr.append(metrics_spc)
metrics_p.append(metrics_pPr)
metrics_r = OxmlElement('w:r')
metrics_rPr = OxmlElement('w:rPr')
metrics_b = OxmlElement('w:b')
metrics_col = OxmlElement('w:color'); metrics_col.set(qn('w:val'), '1A2340')
metrics_rPr.extend([metrics_b, metrics_col])
metrics_r.append(metrics_rPr)
metrics_t = OxmlElement('w:t')
metrics_t.text = ("Key Results: 500 patients | 1,200 admissions | 5,000 IoT readings | "
                  "Readmission rate 11.1% | Anomaly rate 5.3% | ML ROC-AUC 0.751 | "
                  "High-risk patients 36.2%")
metrics_r.append(metrics_t); metrics_p.append(metrics_r)
insert_el_before(ref_el, metrics_p)

# Insert each chart
for i, cf in enumerate(CHART_FILES):
    fname = os.path.basename(cf)
    title = CHART_TITLES.get(fname, fname)

    # Image paragraph
    img_para = doc.add_paragraph()
    img_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    img_para.paragraph_format.space_before = DPt(8)
    run = img_para.add_run()
    run.add_picture(cf, width=DI(5.8))
    img_el = img_para._element
    img_el.getparent().remove(img_el)
    insert_el_before(ref_el, img_el)

    # Caption
    insert_el_before(ref_el, make_caption_el(f"Figure {i+2}. {title}"))

doc.save(DOCX)
import os as _os
print(f"DOCX updated — {len(CHART_FILES)} charts embedded. Size: {_os.path.getsize(DOCX)/1024:.1f} KB")
