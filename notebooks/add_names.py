"""
Add group member names to PPTX title slide and DOCX cover page.
"""
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from docx import Document
from docx.shared import Pt as DPt, RGBColor as DRC
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
PPTX_FILE = os.path.join(BASE, "Smart_Healthcare_FINAL_v2.pptx")
DOCX_FILE = os.path.join(BASE, "Smart_Healthcare_Report_FINAL_v2.docx")
PPTX_SRC  = os.path.join(BASE, "Smart_Healthcare_SUBMISSION.pptx")
DOCX_SRC  = os.path.join(BASE, "Smart_Healthcare_Report_SUBMISSION.docx")

import shutil
shutil.copy2(PPTX_SRC, PPTX_FILE)
shutil.copy2(DOCX_SRC, DOCX_FILE)

MEMBERS = [
    "Emmanuel Nischay Gapti",
    "Rishi Varma Budime",
    "Manikanta Amareswarapu",
    "Gopichandu Pallapu",
    "Trinath Gurrapusala",
]

TEAL  = RGBColor(0x02, 0x80, 0x90)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
NAVY  = RGBColor(0x1A, 0x23, 0x40)
GOLD  = RGBColor(0xF5, 0xA6, 0x23)

# ══════════════════════════════════════════════════════
# PPTX — Update slide 1 (title slide) with member names
# ══════════════════════════════════════════════════════
prs = Presentation(PPTX_FILE)
s1  = prs.slides[0]

# Remove any existing name/group text boxes (keep background + title shapes)
for shape in list(s1.shapes):
    if shape.has_text_frame:
        txt = shape.text_frame.text.strip()
        if any(name.split()[0] in txt for name in MEMBERS) or "Group" in txt or "Members" in txt:
            s1.shapes._spTree.remove(shape.element)

# Add "Group Members" label
label = s1.shapes.add_textbox(Inches(0.5), Inches(4.05), Inches(9.0), Inches(0.35))
lp = label.text_frame.paragraphs[0]
lp.alignment = 1  # center
lr = lp.add_run()
lr.text = "GROUP MEMBERS"
lr.font.size = Pt(9)
lr.font.bold = True
lr.font.color.rgb = GOLD
lr.font.name = "Calibri"

# Add divider line shape
line = s1.shapes.add_shape(1, Inches(2.5), Inches(4.42), Inches(5.0), Inches(0.03))
line.fill.solid(); line.fill.fore_color.rgb = TEAL
line.line.fill.background()

# Add names — two rows
row1 = "  ·  ".join(MEMBERS[:3])
row2 = "  ·  ".join(MEMBERS[3:])

for i, row in enumerate([row1, row2]):
    tb = s1.shapes.add_textbox(Inches(0.3), Inches(4.48 + i*0.38), Inches(9.4), Inches(0.36))
    p = tb.text_frame.paragraphs[0]
    p.alignment = 1
    r = p.add_run()
    r.text = row
    r.font.size = Pt(11)
    r.font.bold = False
    r.font.color.rgb = WHITE
    r.font.name = "Calibri"

# Add course info
course_tb = s1.shapes.add_textbox(Inches(0.3), Inches(5.28), Inches(9.4), Inches(0.32))
cp = course_tb.text_frame.paragraphs[0]
cp.alignment = 1
cr = cp.add_run()
cr.text = "Cloud Computing & Big Data — S3 Final Project  |  EPITA  |  2026"
cr.font.size = Pt(9)
cr.font.color.rgb = RGBColor(0xA0, 0xC4, 0xCC)
cr.font.name = "Calibri"

prs.save(PPTX_FILE)
print(f"PPTX updated: {os.path.getsize(PPTX_FILE)/1024:.0f} KB")

# ══════════════════════════════════════════════════════
# DOCX — Add names to the cover / first page
# ══════════════════════════════════════════════════════
doc = Document(DOCX_FILE)

def make_para(text, size=11, bold=False, color="028090", align=WD_ALIGN_PARAGRAPH.CENTER, space_after=60):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = DPt(space_after // 10)
    r = p.add_run(text)
    r.font.size = DPt(size)
    r.font.bold = bold
    r.font.name = "Calibri"
    r.font.color.rgb = DRC(
        int(color[0:2], 16),
        int(color[2:4], 16),
        int(color[4:6], 16)
    )
    return p

# Find the first paragraph (title) and insert after it
body = doc.element.body
first_para = doc.paragraphs[0]._element

# Build name block elements and insert after first paragraph
def insert_after(ref, new_el):
    ref.addnext(new_el)

# We'll build paragraphs then move them
inserts = []

# Spacer
sp = doc.add_paragraph()
sp.paragraph_format.space_after = DPt(2)
inserts.append(sp._element)

# "Group Members" heading
gp = doc.add_paragraph()
gp.alignment = WD_ALIGN_PARAGRAPH.CENTER
gr = gp.add_run("GROUP MEMBERS")
gr.font.size = DPt(10)
gr.font.bold = True
gr.font.name = "Calibri"
gr.font.color.rgb = DRC(0x02, 0x80, 0x90)
inserts.append(gp._element)

# Each member name
for name in MEMBERS:
    np_ = doc.add_paragraph()
    np_.alignment = WD_ALIGN_PARAGRAPH.CENTER
    np_.paragraph_format.space_after = DPt(1)
    nr = np_.add_run(name)
    nr.font.size = DPt(11)
    nr.font.bold = False
    nr.font.name = "Calibri"
    nr.font.color.rgb = DRC(0x1A, 0x23, 0x40)
    inserts.append(np_._element)

# Course line
cp_ = doc.add_paragraph()
cp_.alignment = WD_ALIGN_PARAGRAPH.CENTER
cp_.paragraph_format.space_before = DPt(4)
cr_ = cp_.add_run("Cloud Computing & Big Data — S3 Final Project  |  EPITA  |  2026")
cr_.font.size = DPt(9)
cr_.font.name = "Calibri"
cr_.font.color.rgb = DRC(0x64, 0x74, 0x8B)
inserts.append(cp_._element)

# Remove from end and insert after first para
for el in inserts:
    el.getparent().remove(el)

ref = first_para
for el in reversed(inserts):
    ref.addnext(el)

doc.save(DOCX_FILE)
print(f"DOCX updated: {os.path.getsize(DOCX_FILE)/1024:.0f} KB")
print("Done! Both files updated with all 5 group member names.")
