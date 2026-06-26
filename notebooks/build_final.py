"""
Adds architecture PNG + 8 dashboard charts to the fresh PPTX.
Also rebuilds the Word report from scratch with all images included.
Run AFTER closing PowerPoint and Word.
"""
import os, json
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

BASE   = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
CHARTS = os.path.join(BASE, "notebooks", "dashboard_output")
ARCH   = os.path.join(BASE, "docs", "architecture_diagram.png")
PPTX_F = os.path.join(BASE, "Smart_Healthcare_Pipeline_FINAL.pptx")

CHART_FILES = sorted([os.path.join(CHARTS,f) for f in os.listdir(CHARTS) if f.endswith('.png')])
CHART_TITLES = [
    "Department KPIs — Readmission Rate & Waiting Time",
    "Monthly Admission & Readmission Trend (2023)",
    "IoT Anomaly Rate & Heart Rate Distribution",
    "Average Cost & Length of Stay by Age Group",
    "Vital Signs Scatter & Top Devices by Anomaly Rate",
    "ML Model — Feature Importance & Confusion Matrix  (ROC-AUC = 0.751)",
    "Patient Risk Category Distribution by Department",
    "Estimated Bed Occupancy by Department (Monthly)",
]

NAVY  = RGBColor(0x1A,0x23,0x40)
TEAL  = RGBColor(0x02,0x80,0x90)
WHITE = RGBColor(0xFF,0xFF,0xFF)
OFF   = RGBColor(0xF7,0xFA,0xFA)

prs   = Presentation(PPTX_F)
blank = prs.slide_layouts[6]

# ── Patch slide 4: replace text-only architecture with real diagram ────────
s4 = prs.slides[3]
for shape in list(s4.shapes):
    s4.shapes._spTree.remove(shape.element)

s4.background.fill.solid()
s4.background.fill.fore_color.rgb = NAVY

badge = s4.shapes.add_shape(1, Inches(0.4), Inches(0.15), Inches(2.5), Inches(0.3))
badge.fill.solid(); badge.fill.fore_color.rgb = TEAL; badge.line.fill.background()
tb = badge.text_frame.paragraphs[0]; tb.alignment = 2
r = tb.add_run(); r.text = "02 · ARCHITECTURE"
r.font.size = Pt(8); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = "Calibri"

title_box = s4.shapes.add_textbox(Inches(0.4), Inches(0.52), Inches(9.2), Inches(0.6))
run = title_box.text_frame.paragraphs[0].add_run()
run.text = "Full Pipeline Architecture — Medallion Data Lake on AWS"
run.font.size = Pt(21); run.font.bold = True; run.font.color.rgb = WHITE; run.font.name = "Calibri"

s4.shapes.add_picture(ARCH, Inches(0.3), Inches(1.18), Inches(9.4), Inches(4.3))

# ── Patch slide 9: dashboard overview grid ────────────────────────────────
s9 = prs.slides[8]
for shape in list(s9.shapes):
    s9.shapes._spTree.remove(shape.element)

s9.background.fill.solid(); s9.background.fill.fore_color.rgb = NAVY

badge9 = s9.shapes.add_shape(1, Inches(0.4), Inches(0.15), Inches(2.8), Inches(0.3))
badge9.fill.solid(); badge9.fill.fore_color.rgb = TEAL; badge9.line.fill.background()
tb9 = badge9.text_frame.paragraphs[0]; tb9.alignment = 2
r9 = tb9.add_run(); r9.text = "06 · DASHBOARD OUTPUT"
r9.font.size = Pt(8); r9.font.bold = True; r9.font.color.rgb = WHITE; r9.font.name = "Calibri"

tb9t = s9.shapes.add_textbox(Inches(0.4), Inches(0.52), Inches(9.2), Inches(0.6))
rr = tb9t.text_frame.paragraphs[0].add_run()
rr.text = "Dashboard & Key Visualizations"
rr.font.size = Pt(21); rr.font.bold = True; rr.font.color.rgb = WHITE; rr.font.name = "Calibri"

# 2×2 grid of 4 charts
grid = [(0,0.3,1.18,4.75,2.08),(1,5.22,1.18,4.75,2.08),
        (6,0.3, 3.36,4.75,2.08),(2,5.22,3.36,4.75,2.08)]
for idx,x,y,w,h in grid:
    s9.shapes.add_picture(CHART_FILES[idx], Inches(x), Inches(y), Inches(w), Inches(h))

# ── Add 8 individual chart slides at the end ──────────────────────────────
for i, (cf, title) in enumerate(zip(CHART_FILES, CHART_TITLES)):
    s = prs.slides.add_slide(blank)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = OFF

    bg2 = s.shapes.add_shape(1, Inches(0), Inches(0), Inches(10), Inches(0.6))
    bg2.fill.solid(); bg2.fill.fore_color.rgb = TEAL; bg2.line.fill.background()

    tb_badge = s.shapes.add_textbox(Inches(0.3), Inches(0.08), Inches(9.4), Inches(0.44))
    p = tb_badge.text_frame.paragraphs[0]
    p.alignment = 2
    r2 = p.add_run(); r2.text = f"Dashboard  [{i+1}/{len(CHART_FILES)}]  —  {title}"
    r2.font.size = Pt(11); r2.font.bold = True; r2.font.color.rgb = WHITE; r2.font.name = "Calibri"

    s.shapes.add_picture(cf, Inches(0.3), Inches(0.68), Inches(9.4), Inches(4.82))

prs.save(PPTX_F)
print(f"PPTX saved: {os.path.getsize(PPTX_F)/1024:.1f} KB  ({len(prs.slides)} slides)")

# ── Rebuild Word report with all images ───────────────────────────────────
from docx import Document
from docx.shared import Inches as DI, Pt as DPt, RGBColor as DRC, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

DOCX_OUT = os.path.join(BASE, "Smart_Healthcare_Technical_Report_FINAL.docx")

# Re-run the original report builder but save to _FINAL
import subprocess, sys
result = subprocess.run(
    [sys.executable,
     r"C:\Users\Yoga6 6PIN\AppData\Roaming\Claude\local-agent-mode-sessions\skills-plugin\8d9ca039-01c3-4339-995f-07e69097c6b1\5639dbba-36a8-4b14-8aca-a850c14adc66\skills\docx\build_report.py"],
    cwd=r"C:\Users\Yoga6 6PIN\AppData\Roaming\Claude\local-agent-mode-sessions\skills-plugin\8d9ca039-01c3-4339-995f-07e69097c6b1\5639dbba-36a8-4b14-8aca-a850c14adc66\skills\docx",
    capture_output=True, text=True, env={**os.environ, 'PYTHONIOENCODING':'utf-8'}
)
print(result.stdout.strip() or result.stderr.strip())

DOCX_TEMP = r"C:\Users\Yoga6 6PIN\AppData\Roaming\Claude\local-agent-mode-sessions\skills-plugin\8d9ca039-01c3-4339-995f-07e69097c6b1\5639dbba-36a8-4b14-8aca-a850c14adc66\skills\docx\Smart_Healthcare_Technical_Report.docx"

doc = Document(DOCX_TEMP)

# Find "2. Architecture Diagram" heading and insert arch image + charts
from docx.oxml import OxmlElement

def insert_before(ref, new_el):
    ref.addprevious(new_el)

def caption_el(text, fig_num):
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    jc = OxmlElement('w:jc'); jc.set(qn('w:val'), 'center')
    spc = OxmlElement('w:spacing'); spc.set(qn('w:after'), '100')
    pPr.extend([jc, spc]); p.append(pPr)
    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    i = OxmlElement('w:i'); sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '18')
    col = OxmlElement('w:color'); col.set(qn('w:val'), '64748B')
    rPr.extend([i, sz, col]); r.append(rPr)
    t = OxmlElement('w:t'); t.text = f"Figure {fig_num}. {text}"
    r.append(t); p.append(r)
    return p

def image_el(doc, path, width_inches):
    tmp_p = doc.add_paragraph()
    tmp_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = tmp_p.add_run()
    run.add_picture(path, width=DI(width_inches))
    el = tmp_p._element
    el.getparent().remove(el)
    return el

# Find "2. Architecture Diagram" para
arch_ref = next((p._element for p in doc.paragraphs if "Architecture Diagram" in p.text), None)
if arch_ref:
    insert_before(arch_ref.getnext(), image_el(doc, ARCH, 6.0))
    insert_before(arch_ref.getnext().getnext() if arch_ref.getnext() is not None else arch_ref,
                  caption_el("Smart Healthcare Pipeline — AWS Medallion Architecture", 1))

# Find "6. Dashboard Output" and insert charts after it
fig = 2
for para in doc.paragraphs:
    if para.text.strip() == "6. Dashboard Output":
        ref = para._element
        # key metrics
        metrics_p = OxmlElement('w:p')
        mr = OxmlElement('w:r')
        mrPr = OxmlElement('w:rPr')
        mb = OxmlElement('w:b'); mc = OxmlElement('w:color'); mc.set(qn('w:val'),'028090')
        mrPr.extend([mb,mc]); mr.append(mrPr)
        mt = OxmlElement('w:t')
        mt.text = "Key Results: 500 patients | 1,200 admissions | 5,000 IoT readings | Readmission 11.1% | Anomaly 5.3% | ML ROC-AUC 0.751 | High-risk 36.2%"
        mr.append(mt); metrics_p.append(mr)
        ref.addnext(metrics_p)
        insert_after = metrics_p

        for i, (cf, title) in enumerate(zip(CHART_FILES, CHART_TITLES)):
            img = image_el(doc, cf, 5.8)
            cap = caption_el(title, fig)
            insert_after.addnext(cap)
            insert_after.addnext(img)
            insert_after = cap
            fig += 1
        break

doc.save(DOCX_OUT)
print(f"DOCX saved: {os.path.getsize(DOCX_OUT)/1024:.1f} KB")
