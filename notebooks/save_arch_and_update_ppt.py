"""
Save new architecture SVG, convert to PNG, update PPT slide 4.
"""
import os, sys

BASE = r"C:\Users\Yoga6 6PIN\OneDrive - EPITA\Documents\Assignments(S3)\big data project"
SVG_OUT  = os.path.join(BASE, "docs", "architecture_diagram_new.svg")
PNG_OUT  = os.path.join(BASE, "docs", "architecture_diagram_new.png")
PPTX_IN  = os.path.join(BASE, "Smart_Healthcare_UPDATED.pptx")
PPTX_OUT = os.path.join(BASE, "Smart_Healthcare_FINAL_SUBMIT.pptx")

# ── 1. Write SVG ──────────────────────────────────────────────────────────────
svg_content = r"""<svg viewBox="0 0 1100 720" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <marker id="a1" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#02C39A"/></marker>
    <marker id="a2" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#F5A623"/></marker>
    <marker id="a3" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#E74C3C"/></marker>
    <marker id="a4" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#4A90D9"/></marker>
    <marker id="a5" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path d="M0,0 L0,6 L8,3 z" fill="#9B59B6"/></marker>
  </defs>
  <rect width="1100" height="720" fill="#1A2340"/>
  <text x="550" y="36" text-anchor="middle" fill="#FFFFFF" font-size="17" font-weight="bold" font-family="Arial">Cloud-Based Data Analytics and AI Pipeline for Smart Healthcare</text>
  <text x="550" y="54" text-anchor="middle" fill="#02C39A" font-size="11" font-family="Arial">AWS Architecture - Medallion Data Lake (Bronze / Silver / Gold)</text>
  <!-- Zone boxes -->
  <rect x="30" y="68" width="200" height="588" rx="10" fill="#02C39A" fill-opacity="0.05" stroke="#02C39A" stroke-width="1" stroke-dasharray="6,3"/>
  <text x="130" y="86" text-anchor="middle" fill="#02C39A" font-size="10" font-weight="bold" font-family="Arial">INGESTION</text>
  <rect x="245" y="68" width="200" height="588" rx="10" fill="#F5A623" fill-opacity="0.05" stroke="#F5A623" stroke-width="1" stroke-dasharray="6,3"/>
  <text x="345" y="86" text-anchor="middle" fill="#F5A623" font-size="10" font-weight="bold" font-family="Arial">ETL / TRANSFORM</text>
  <rect x="460" y="68" width="185" height="588" rx="10" fill="#4A90D9" fill-opacity="0.05" stroke="#4A90D9" stroke-width="1" stroke-dasharray="6,3"/>
  <text x="552" y="86" text-anchor="middle" fill="#4A90D9" font-size="10" font-weight="bold" font-family="Arial">STORAGE (S3)</text>
  <rect x="660" y="68" width="200" height="588" rx="10" fill="#9B59B6" fill-opacity="0.05" stroke="#9B59B6" stroke-width="1" stroke-dasharray="6,3"/>
  <text x="760" y="86" text-anchor="middle" fill="#9B59B6" font-size="10" font-weight="bold" font-family="Arial">ANALYTICS</text>
  <rect x="875" y="68" width="200" height="588" rx="10" fill="#E74C3C" fill-opacity="0.05" stroke="#E74C3C" stroke-width="1" stroke-dasharray="6,3"/>
  <text x="975" y="86" text-anchor="middle" fill="#E74C3C" font-size="10" font-weight="bold" font-family="Arial">AI &amp; VISUALIZATION</text>
  <!-- INGESTION services -->
  <rect x="55" y="108" width="150" height="70" rx="8" fill="#0D3B2E" stroke="#02C39A" stroke-width="1.5"/>
  <rect x="80" y="118" width="30" height="30" rx="4" fill="#02C39A" opacity="0.3"/>
  <text x="95" y="138" text-anchor="middle" fill="#02C39A" font-size="14" font-family="Arial">D</text>
  <text x="130" y="148" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Synthetic Data</text>
  <text x="130" y="164" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">CSV / JSON - 6,700 records</text>
  <rect x="55" y="225" width="150" height="70" rx="8" fill="#2D1B00" stroke="#F5A623" stroke-width="1.5"/>
  <rect x="80" y="235" width="30" height="30" rx="4" fill="#F5A623" opacity="0.3"/>
  <text x="95" y="255" text-anchor="middle" fill="#F5A623" font-size="14" font-family="Arial">K</text>
  <text x="130" y="265" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Kinesis Firehose</text>
  <text x="130" y="281" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Real-time IoT Stream</text>
  <rect x="55" y="342" width="150" height="70" rx="8" fill="#1A0D2E" stroke="#9B59B6" stroke-width="1.5"/>
  <rect x="80" y="352" width="30" height="30" rx="4" fill="#9B59B6" opacity="0.3"/>
  <text x="95" y="372" text-anchor="middle" fill="#9B59B6" font-size="14" font-family="Arial">L</text>
  <text x="130" y="382" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">AWS Lambda</text>
  <text x="130" y="398" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Data Ingestion Trigger</text>
  <rect x="55" y="459" width="150" height="70" rx="8" fill="#1A0000" stroke="#E74C3C" stroke-width="1.5"/>
  <rect x="80" y="469" width="30" height="30" rx="4" fill="#E74C3C" opacity="0.3"/>
  <text x="95" y="489" text-anchor="middle" fill="#E74C3C" font-size="14" font-family="Arial">CW</text>
  <text x="130" y="499" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">CloudWatch Events</text>
  <text x="130" y="515" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Daily 07:00 UTC</text>
  <rect x="55" y="576" width="150" height="68" rx="8" fill="#001A1A" stroke="#02C39A" stroke-width="1.5"/>
  <rect x="80" y="586" width="30" height="28" rx="4" fill="#02C39A" opacity="0.3"/>
  <text x="95" y="605" text-anchor="middle" fill="#02C39A" font-size="11" font-family="Arial">CF</text>
  <text x="130" y="615" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">CloudFormation</text>
  <text x="130" y="631" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Infrastructure as Code</text>
  <!-- ETL services -->
  <rect x="270" y="108" width="150" height="70" rx="8" fill="#1A0D2E" stroke="#9B59B6" stroke-width="1.5"/>
  <rect x="295" y="118" width="30" height="30" rx="4" fill="#9B59B6" opacity="0.3"/>
  <text x="310" y="138" text-anchor="middle" fill="#9B59B6" font-size="14" font-family="Arial">L</text>
  <text x="345" y="148" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">AWS Lambda</text>
  <text x="345" y="164" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Glue Pipeline Trigger</text>
  <rect x="270" y="225" width="150" height="70" rx="8" fill="#2D1B00" stroke="#F5A623" stroke-width="1.5"/>
  <rect x="295" y="235" width="30" height="30" rx="4" fill="#F5A623" opacity="0.3"/>
  <text x="310" y="255" text-anchor="middle" fill="#F5A623" font-size="14" font-family="Arial">G1</text>
  <text x="345" y="265" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">AWS Glue Job 1</text>
  <text x="345" y="281" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Bronze to Silver</text>
  <rect x="270" y="342" width="150" height="70" rx="8" fill="#2D1B00" stroke="#F5A623" stroke-width="1.5"/>
  <rect x="295" y="352" width="30" height="30" rx="4" fill="#F5A623" opacity="0.3"/>
  <text x="310" y="372" text-anchor="middle" fill="#F5A623" font-size="14" font-family="Arial">G2</text>
  <text x="345" y="382" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">AWS Glue Job 2</text>
  <text x="345" y="398" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Silver to Gold</text>
  <rect x="270" y="459" width="150" height="70" rx="8" fill="#2D1B00" stroke="#F5A623" stroke-width="1.5"/>
  <rect x="295" y="469" width="30" height="30" rx="4" fill="#F5A623" opacity="0.3"/>
  <text x="310" y="489" text-anchor="middle" fill="#F5A623" font-size="14" font-family="Arial">GC</text>
  <text x="345" y="499" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Glue Crawler x2</text>
  <text x="345" y="515" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Schema Discovery</text>
  <rect x="270" y="576" width="150" height="68" rx="8" fill="#2D1B00" stroke="#F5A623" stroke-width="1.5"/>
  <rect x="295" y="586" width="30" height="28" rx="4" fill="#F5A623" opacity="0.3"/>
  <text x="310" y="604" text-anchor="middle" fill="#F5A623" font-size="11" font-family="Arial">DC</text>
  <text x="345" y="615" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Glue Data Catalog</text>
  <text x="345" y="631" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Metadata Store</text>
  <!-- STORAGE -->
  <rect x="475" y="108" width="155" height="65" rx="8" fill="#1A1000" stroke="#CD7F32" stroke-width="2"/>
  <circle cx="510" cy="140" r="18" fill="#CD7F32" opacity="0.25"/>
  <text x="510" y="145" text-anchor="middle" fill="#CD7F32" font-size="11" font-weight="bold" font-family="Arial">S3</text>
  <text x="557" y="135" text-anchor="middle" fill="#CD7F32" font-size="10" font-weight="bold" font-family="Arial">BRONZE ZONE</text>
  <text x="557" y="153" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Raw CSV / JSON</text>
  <rect x="475" y="242" width="155" height="65" rx="8" fill="#141414" stroke="#C0C0C0" stroke-width="2"/>
  <circle cx="510" cy="274" r="18" fill="#C0C0C0" opacity="0.25"/>
  <text x="510" y="279" text-anchor="middle" fill="#C0C0C0" font-size="11" font-weight="bold" font-family="Arial">S3</text>
  <text x="557" y="269" text-anchor="middle" fill="#C0C0C0" font-size="10" font-weight="bold" font-family="Arial">SILVER ZONE</text>
  <text x="557" y="287" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Clean Parquet</text>
  <rect x="475" y="376" width="155" height="65" rx="8" fill="#1A1400" stroke="#FFD700" stroke-width="2"/>
  <circle cx="510" cy="408" r="18" fill="#FFD700" opacity="0.25"/>
  <text x="510" y="413" text-anchor="middle" fill="#FFD700" font-size="11" font-weight="bold" font-family="Arial">S3</text>
  <text x="557" y="403" text-anchor="middle" fill="#FFD700" font-size="10" font-weight="bold" font-family="Arial">GOLD ZONE</text>
  <text x="557" y="421" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Analytics Ready</text>
  <rect x="475" y="500" width="155" height="65" rx="8" fill="#0D1B2A" stroke="#4A90D9" stroke-width="1.5"/>
  <circle cx="510" cy="532" r="18" fill="#4A90D9" opacity="0.25"/>
  <text x="510" y="537" text-anchor="middle" fill="#4A90D9" font-size="11" font-weight="bold" font-family="Arial">S3</text>
  <text x="557" y="527" text-anchor="middle" fill="#4A90D9" font-size="10" font-weight="bold" font-family="Arial">ATHENA RESULTS</text>
  <text x="557" y="545" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Query Outputs</text>
  <!-- ANALYTICS -->
  <rect x="680" y="242" width="155" height="70" rx="8" fill="#0D1B2A" stroke="#4A90D9" stroke-width="1.5"/>
  <circle cx="710" cy="277" r="18" fill="#4A90D9" opacity="0.25"/>
  <text x="710" y="282" text-anchor="middle" fill="#4A90D9" font-size="11" font-weight="bold" font-family="Arial">ATH</text>
  <text x="757" y="272" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Amazon Athena</text>
  <text x="757" y="288" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Serverless SQL</text>
  <text x="757" y="302" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">10 Analytics Queries</text>
  <!-- AI AND VIZ -->
  <rect x="893" y="130" width="155" height="70" rx="8" fill="#1A001A" stroke="#9B59B6" stroke-width="1.5"/>
  <circle cx="923" cy="165" r="18" fill="#9B59B6" opacity="0.25"/>
  <text x="923" y="170" text-anchor="middle" fill="#9B59B6" font-size="10" font-weight="bold" font-family="Arial">QS</text>
  <text x="970" y="160" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Amazon QuickSight</text>
  <text x="970" y="176" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">8 Live Charts</text>
  <text x="970" y="192" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Interactive Dashboard</text>
  <rect x="893" y="260" width="155" height="70" rx="8" fill="#001A00" stroke="#02C39A" stroke-width="1.5"/>
  <circle cx="923" cy="295" r="18" fill="#02C39A" opacity="0.25"/>
  <text x="923" y="300" text-anchor="middle" fill="#02C39A" font-size="10" font-weight="bold" font-family="Arial">SM</text>
  <text x="970" y="290" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="bold" font-family="Arial">Amazon SageMaker</text>
  <text x="970" y="306" text-anchor="middle" fill="#A0C4CC" font-size="9" font-family="Arial">Random Forest ML</text>
  <text x="970" y="320" text-anchor="middle" fill="#02C39A" font-size="9" font-weight="bold" font-family="Arial">ROC-AUC = 0.737</text>
  <!-- ARROWS -->
  <line x1="205" y1="143" x2="473" y2="143" stroke="#02C39A" stroke-width="1.5" marker-end="url(#a1)"/>
  <line x1="130" y1="342" x2="130" y2="297" stroke="#9B59B6" stroke-width="1.5" marker-end="url(#a5)"/>
  <line x1="205" y1="260" x2="473" y2="160" stroke="#F5A623" stroke-width="1.5" marker-end="url(#a2)"/>
  <line x1="205" y1="490" x2="268" y2="155" stroke="#E74C3C" stroke-width="1.5" stroke-dasharray="5,3" marker-end="url(#a3)"/>
  <line x1="345" y1="178" x2="345" y2="223" stroke="#9B59B6" stroke-width="1.5" marker-end="url(#a5)"/>
  <line x1="475" y1="155" x2="422" y2="255" stroke="#CD7F32" stroke-width="1.5" marker-end="url(#a1)"/>
  <line x1="422" y1="268" x2="473" y2="268" stroke="#F5A623" stroke-width="1.5" marker-end="url(#a2)"/>
  <line x1="475" y1="290" x2="422" y2="368" stroke="#C0C0C0" stroke-width="1.5" marker-end="url(#a1)"/>
  <line x1="422" y1="385" x2="473" y2="405" stroke="#F5A623" stroke-width="1.5" marker-end="url(#a2)"/>
  <line x1="345" y1="459" x2="475" y2="295" stroke="#F5A623" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#a2)"/>
  <line x1="345" y1="529" x2="345" y2="574" stroke="#F5A623" stroke-width="1.5" marker-end="url(#a2)"/>
  <line x1="422" y1="612" x2="678" y2="295" stroke="#F5A623" stroke-width="1" stroke-dasharray="4,3" marker-end="url(#a2)"/>
  <line x1="632" y1="408" x2="678" y2="290" stroke="#FFD700" stroke-width="1.5" marker-end="url(#a1)"/>
  <line x1="720" y1="314" x2="632" y2="518" stroke="#4A90D9" stroke-width="1.5" stroke-dasharray="4,3" marker-end="url(#a4)"/>
  <line x1="837" y1="270" x2="891" y2="185" stroke="#9B59B6" stroke-width="1.5" marker-end="url(#a5)"/>
  <line x1="632" y1="408" x2="891" y2="305" stroke="#02C39A" stroke-width="1.5" marker-end="url(#a1)"/>
  <!-- LEGEND -->
  <rect x="30" y="662" width="1040" height="50" rx="6" fill="#0D1221"/>
  <text x="50" y="682" fill="#FFFFFF" font-size="9" font-weight="bold" font-family="Arial">LEGEND:</text>
  <line x1="108" y1="678" x2="138" y2="678" stroke="#02C39A" stroke-width="2" marker-end="url(#a1)"/>
  <text x="143" y="682" fill="#A0C4CC" font-size="9" font-family="Arial">Data Flow</text>
  <line x1="208" y1="678" x2="238" y2="678" stroke="#F5A623" stroke-width="2" marker-end="url(#a2)"/>
  <text x="243" y="682" fill="#A0C4CC" font-size="9" font-family="Arial">ETL Flow</text>
  <line x1="306" y1="678" x2="336" y2="678" stroke="#E74C3C" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#a3)"/>
  <text x="341" y="682" fill="#A0C4CC" font-size="9" font-family="Arial">Schedule Trigger</text>
  <line x1="435" y1="678" x2="465" y2="678" stroke="#4A90D9" stroke-width="1.5" stroke-dasharray="4,2" marker-end="url(#a4)"/>
  <text x="470" y="682" fill="#A0C4CC" font-size="9" font-family="Arial">Query Results</text>
  <text x="560" y="682" fill="#CD7F32" font-size="9" font-family="Arial">Bronze</text>
  <text x="610" y="682" fill="#C0C0C0" font-size="9" font-family="Arial">Silver</text>
  <text x="655" y="682" fill="#FFD700" font-size="9" font-family="Arial">Gold</text>
  <text x="700" y="682" fill="#02C39A" font-size="9" font-weight="bold" font-family="Arial">500 patients | 1,200 admissions | 5,000 IoT | ROC-AUC 0.737 | Cost &lt;$0.20</text>
  <text x="50" y="702" fill="#A0C4CC" font-size="9" font-family="Arial">SERVICES: Lambda x2  |  Glue Jobs x2 + Crawler + Catalog  |  Kinesis Firehose  |  Athena  |  QuickSight  |  SageMaker ML  |  CloudWatch  |  CloudFormation  |  S3 Data Lake</text>
</svg>"""

with open(SVG_OUT, 'w', encoding='utf-8') as f:
    f.write(svg_content)
print(f"SVG saved: {SVG_OUT}")

# ── 2. Convert SVG → PNG using cairosvg or Edge ───────────────────────────────
try:
    import cairosvg
    cairosvg.svg2png(url=SVG_OUT, write_to=PNG_OUT, output_width=1100, output_height=720)
    print(f"PNG saved via cairosvg: {PNG_OUT}")
except Exception as e:
    print(f"cairosvg failed: {e} — trying Edge browser...")
    import subprocess, time
    html = f'<html><body style="margin:0;background:#1A2340"><img src="{SVG_OUT}" width="1100" height="720"/></body></html>'
    html_path = SVG_OUT.replace('.svg', '_temp.html')
    with open(html_path, 'w') as hf:
        hf.write(html)
    subprocess.Popen([
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        "--headless", "--disable-gpu",
        f"--screenshot={PNG_OUT}",
        f"--window-size=1100,720",
        f"file:///{html_path}"
    ])
    time.sleep(4)
    if os.path.exists(PNG_OUT):
        print(f"PNG saved via Edge: {PNG_OUT}")
    else:
        print("Edge also failed — will use SVG directly in PPTX")
        PNG_OUT = None

# ── 3. Update PPTX slide 4 with new architecture image ────────────────────────
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

prs  = Presentation(PPTX_IN)
NAVY = RGBColor(0x1A, 0x23, 0x40)
TEAL = RGBColor(0x02, 0x80, 0x90)
WHITE= RGBColor(0xFF, 0xFF, 0xFF)

# Find Slide 4 (index 3)
s4 = prs.slides[3]
for shape in list(s4.shapes):
    s4.shapes._spTree.remove(shape.element)

s4.background.fill.solid()
s4.background.fill.fore_color.rgb = NAVY

# Header badge
badge = s4.shapes.add_shape(1, Inches(0.3), Inches(0.1), Inches(3.5), Inches(0.32))
badge.fill.solid(); badge.fill.fore_color.rgb = TEAL
badge.line.fill.background()
bp = badge.text_frame.paragraphs[0]; bp.alignment = 2
br = bp.add_run(); br.text = "02 · ARCHITECTURE"
br.font.size = Pt(8); br.font.bold = True
br.font.color.rgb = WHITE; br.font.name = "Calibri"

# Title
tb = s4.shapes.add_textbox(Inches(0.3), Inches(0.48), Inches(9.4), Inches(0.55))
p = tb.text_frame.paragraphs[0]; p.alignment = 1
r = p.add_run()
r.text = "Full Pipeline Architecture — Medallion Data Lake on AWS"
r.font.size = Pt(18); r.font.bold = True
r.font.color.rgb = WHITE; r.font.name = "Calibri"

# Insert image
img_path = PNG_OUT if (PNG_OUT and os.path.exists(PNG_OUT)) else SVG_OUT
try:
    s4.shapes.add_picture(img_path, Inches(0.15), Inches(1.1), Inches(9.7), Inches(5.2))
    print(f"Architecture image inserted into slide 4")
except Exception as e:
    print(f"Image insert failed: {e}")
    # Fallback text
    fb = s4.shapes.add_textbox(Inches(0.5), Inches(2.0), Inches(9.0), Inches(3.5))
    fb.text_frame.text = "Architecture diagram: SVG saved at docs/architecture_diagram_new.svg"

prs.save(PPTX_OUT)
print(f"\nPPTX saved: {PPTX_OUT}")
print(f"Total slides: {len(prs.slides)}")
print("\nDone!")
