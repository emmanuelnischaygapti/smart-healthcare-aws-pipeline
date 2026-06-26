"""
Embeds architecture + 8 dashboard charts into PPTX and DOCX.
Saves to new filenames to avoid file-lock issues.
"""
import os, sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from docx import Document
from docx.shared import Inches as DI, Pt as DPt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE   = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
CHARTS = os.path.join(BASE, "notebooks", "dashboard_output")
ARCH   = os.path.join(BASE, "docs", "architecture_diagram.png")
PPTX_IN  = os.path.join(BASE, "Smart_Healthcare_Pipeline_FINAL.pptx")
PPTX_OUT = os.path.join(BASE, "Smart_Healthcare_SUBMISSION.pptx")
DOCX_IN  = os.path.join(BASE, "Smart_Healthcare_Technical_Report.docx")
DOCX_OUT = os.path.join(BASE, "Smart_Healthcare_Report_SUBMISSION.docx")

CHART_FILES = sorted([os.path.join(CHARTS, f) for f in os.listdir(CHARTS) if f.endswith('.png')])
CHART_TITLES = [
    "Department KPIs — Readmission Rate & Waiting Time",
    "Monthly Admission & Readmission Trend (2023)",
    "IoT Anomaly Rate & Heart Rate Distribution",
    "Average Cost & Length of Stay by Age Group",
    "Vital Signs Scatter & Top Devices by Anomaly Rate",
    "ML Model — Feature Importance & Confusion Matrix (ROC-AUC = 0.751)",
    "Patient Risk Category Distribution by Department",
    "Estimated Bed Occupancy by Department (Monthly)",
]

NAVY  = RGBColor(0x1A, 0x23, 0x40)
TEAL  = RGBColor(0x02, 0x80, 0x90)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF   = RGBColor(0xF7, 0xFA, 0xFA)

# ══════════════════════════════════════════════════════
# PPTX
# ══════════════════════════════════════════════════════
print("Building PPTX...")
prs   = Presentation(PPTX_IN)
blank = prs.slide_layouts[6]

def clear_slide(s):
    for shape in list(s.shapes):
        s.shapes._spTree.remove(shape.element)

def add_badge(s, x, y, w, h, text, bg=TEAL):
    badge = s.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h))
    badge.fill.solid(); badge.fill.fore_color.rgb = bg
    badge.line.fill.background()
    tb = badge.text_frame.paragraphs[0]; tb.alignment = 2
    r = tb.add_run(); r.text = text
    r.font.size = Pt(8); r.font.bold = True
    r.font.color.rgb = WHITE; r.font.name = "Calibri"

def add_title(s, x, y, w, h, text, size=21, color=WHITE):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    run = tb.text_frame.paragraphs[0].add_run()
    run.text = text; run.font.size = Pt(size); run.font.bold = True
    run.font.color.rgb = color; run.font.name = "Calibri"

# Slide 4 — Architecture
s4 = prs.slides[3]
clear_slide(s4)
s4.background.fill.solid(); s4.background.fill.fore_color.rgb = NAVY
add_badge(s4, 0.4, 0.15, 2.5, 0.3, "02 · ARCHITECTURE")
add_title(s4, 0.4, 0.52, 9.2, 0.6, "Full Pipeline Architecture — Medallion Data Lake on AWS")
s4.shapes.add_picture(ARCH, Inches(0.3), Inches(1.18), Inches(9.4), Inches(4.3))

# Slide 9 — Dashboard grid overview
s9 = prs.slides[8]
clear_slide(s9)
s9.background.fill.solid(); s9.background.fill.fore_color.rgb = NAVY
add_badge(s9, 0.4, 0.15, 2.8, 0.3, "06 · DASHBOARD OUTPUT")
add_title(s9, 0.4, 0.52, 9.2, 0.6, "Dashboard & Key Visualizations")
for idx, x, y, w, h in [(0,0.3,1.18,4.75,2.08),(1,5.22,1.18,4.75,2.08),
                          (6,0.3,3.36,4.75,2.08),(2,5.22,3.36,4.75,2.08)]:
    s9.shapes.add_picture(CHART_FILES[idx], Inches(x), Inches(y), Inches(w), Inches(h))

# Append 8 individual chart slides
for i, (cf, title) in enumerate(zip(CHART_FILES, CHART_TITLES)):
    s = prs.slides.add_slide(blank)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = OFF
    hdr = s.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.6))
    hdr.fill.solid(); hdr.fill.fore_color.rgb = TEAL; hdr.line.fill.background()
    add_badge(s, 0.3, 0.08, 9.4, 0.44, f"Chart {i+1}/{len(CHART_FILES)}  —  {title}", bg=TEAL)
    s.shapes.add_picture(cf, Inches(0.3), Inches(0.68), Inches(9.4), Inches(4.82))

prs.save(PPTX_OUT)
print(f"  PPTX saved: {PPTX_OUT.split(chr(92))[-1]}  ({os.path.getsize(PPTX_OUT)/1024:.0f} KB, {len(prs.slides)} slides)")

# ══════════════════════════════════════════════════════
# DOCX
# ══════════════════════════════════════════════════════
print("Building DOCX...")
doc = Document(DOCX_IN)

def image_el(doc, path, width_in):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(path, width=DI(width_in))
    el = p._element; el.getparent().remove(el)
    return el

def caption_el(text, fig_num):
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'), 'center')
    spc = OxmlElement('w:spacing'); spc.set(qn('w:after'), '120')
    pPr.extend([jc, spc]); p.append(pPr)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    i_el = OxmlElement('w:i')
    rPr.append(i_el)
    sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '18')
    col = OxmlElement('w:color'); col.set(qn('w:val'), '555555')
    rPr.extend([sz, col]); r.append(rPr)
    t = OxmlElement('w:t'); t.text = f"Figure {fig_num}. {text}"
    r.append(t); p.append(r)
    return p

# Find Section 6 heading
fig = 2
for para in doc.paragraphs:
    txt = para.text.strip()
    if "Dashboard Output" in txt or txt.startswith("6."):
        ref = para._element
        # Insert key results line
        kp = OxmlElement('w:p')
        kr = OxmlElement('w:r')
        krPr = OxmlElement('w:rPr')
        kb = OxmlElement('w:b'); kc = OxmlElement('w:color'); kc.set(qn('w:val'), '028090')
        krPr.extend([kb, kc]); kr.append(krPr)
        kt = OxmlElement('w:t')
        kt.text = ("Pipeline Results: 500 patients | 1,200 admissions | 5,000 IoT readings | "
                   "Readmission Rate 11.1% | Anomaly Rate 5.3% | ML ROC-AUC 0.751 | High-Risk Patients 36.2%")
        kr.append(kt); kp.append(kr)
        ref.addnext(kp)
        cur = kp

        for i, (cf, title) in enumerate(zip(CHART_FILES, CHART_TITLES)):
            img = image_el(doc, cf, 5.8)
            cap = caption_el(title, fig + i)
            cur.addnext(cap)
            cur.addnext(img)
            cur = cap
        break

doc.save(DOCX_OUT)
print(f"  DOCX saved: {DOCX_OUT.split(chr(92))[-1]}  ({os.path.getsize(DOCX_OUT)/1024:.0f} KB)")
print("\nDone! Both submission files are ready.")
