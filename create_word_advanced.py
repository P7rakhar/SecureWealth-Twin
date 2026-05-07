import sys
import os
try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import nsdecls
    from docx.oxml import parse_xml
except ImportError:
    print("python-docx not installed.")
    sys.exit(1)

def set_cell_margins(cell, top, bottom, start, end):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    tcMar = parse_xml(r'<w:tcMar %s><w:top w:w="%d" w:type="dxa"/><w:left w:w="%d" w:type="dxa"/><w:bottom w:w="%d" w:type="dxa"/><w:right w:w="%d" w:type="dxa"/></w:tcMar>' % (
        nsdecls('w'), top, start, bottom, end))
    tcPr.append(tcMar)

def create_advanced_concept_note():
    doc = Document()

    # Extreme Narrow Margins to maximize space
    for section in doc.sections:
        section.top_margin = Inches(0.4)
        section.bottom_margin = Inches(0.4)
        section.left_margin = Inches(0.4)
        section.right_margin = Inches(0.4)

    # Colors
    GREEN = RGBColor(0, 90, 49)
    GOLD = RGBColor(217, 119, 6)
    DARK = RGBColor(15, 23, 42)

    # TITLE
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = title.add_run('SECUREWEALTH TWIN')
    tr.font.size = Pt(26)
    tr.font.bold = True
    tr.font.color.rgb = GREEN

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub.paragraph_format.space_after = Pt(4)
    sr = sub.add_run('A Paradigm-Shifting Cognitive Financial Twin & Zero-Trust Architecture')
    sr.font.size = Pt(11)
    sr.font.bold = True
    sr.font.color.rgb = GOLD

    team = doc.add_paragraph()
    team.alignment = WD_ALIGN_PARAGRAPH.CENTER
    team.paragraph_format.space_after = Pt(10)
    tmr = team.add_run('Presented by Team 28: Prakhar Chandra, Aman Pal, Anmol Middha, Pratyush Verma, Aryan Kumar, Tannu')
    tmr.font.size = Pt(8.5)
    tmr.font.italic = True

    # 1. THE ARCHITECTURAL VISION
    h1 = doc.add_paragraph()
    hr1 = h1.add_run('I. THE COGNITIVE VISION & TRUST DEFICIT')
    hr1.font.bold = True
    hr1.font.size = Pt(11)
    hr1.font.color.rgb = GREEN
    h1.paragraph_format.space_after = Pt(2)

    p1 = doc.add_paragraph()
    p1.paragraph_format.line_spacing = 1.0
    p1.paragraph_format.space_after = Pt(8)
    pr1 = p1.add_run("The global financial ecosystem is hemorrhaging trust due to coerced wealth fraud executed via legitimate OTPs on known devices. Legacy binary rule-engines fail because they verify identity, not intent. SecureWealth Twin obliterates this trust deficit. It orchestrates hyper-personalized wealth acceleration while enforcing a military-grade, continuous behavioral shield around every transaction. We do not just secure capital; we engineer absolute, mathematical peace of mind.")
    pr1.font.size = Pt(9.5)
    pr1.font.color.rgb = DARK

    # Table for Image + Pillars
    table = doc.add_table(rows=1, cols=2)
    table.autofit = False
    table.columns[0].width = Inches(4.5)
    table.columns[1].width = Inches(3.0)

    cell_left = table.cell(0, 0)
    cell_right = table.cell(0, 1)
    
    set_cell_margins(cell_left, 0, 0, 0, 100)
    set_cell_margins(cell_right, 0, 0, 100, 0)

    # Left Cell: The Pillars
    p_h2 = cell_left.add_paragraph()
    p_hr2 = p_h2.add_run('II. THE DUAL-CORE SYMBIOTIC ARCHITECTURE')
    p_hr2.font.bold = True
    p_hr2.font.size = Pt(11)
    p_hr2.font.color.rgb = GREEN

    # Pillar 1
    p_p1 = cell_left.add_paragraph()
    p_p1.paragraph_format.space_after = Pt(2)
    r_p1a = p_p1.add_run('CORE 1: Cognitive Wealth Intelligence (The "Grow" Matrix)')
    r_p1a.font.bold = True
    r_p1a.font.size = Pt(10)
    r_p1a.font.color.rgb = GOLD
    
    p_p1_body = cell_left.add_paragraph()
    p_p1_body.paragraph_format.line_spacing = 1.0
    p_p1_body.paragraph_format.space_after = Pt(6)
    p_p1_body.add_run('• Omniscient Synthesis: ').font.bold = True
    p_p1_body.runs[0].font.size = Pt(9)
    r1b = p_p1_body.add_run('Ingests fragmented financial footprints across institutions (via Account Aggregator APIs) to synthesize a singular, omnipresent financial profile.\n')
    r1b.font.size = Pt(9)
    p_p1_body.add_run('• Generative Alpha: ').font.bold = True
    p_p1_body.runs[2].font.size = Pt(9)
    r1c = p_p1_body.add_run('Deploys Mistral-7b atop Snowflake Cortex to execute multi-dimensional scenario modeling, autonomously surfacing predictive SIP strategies and algorithmic tax-optimization trajectories.\n')
    r1c.font.size = Pt(9)
    p_p1_body.add_run('• Predictive Market Dynamics: ').font.bold = True
    p_p1_body.runs[4].font.size = Pt(9)
    r1d = p_p1_body.add_run('Cross-references macroeconomic variables to issue preemptive portfolio rebalancing commands before market shifts.')
    r1d.font.size = Pt(9)

    # Pillar 2
    p_p2 = cell_left.add_paragraph()
    p_p2.paragraph_format.space_after = Pt(2)
    r_p2a = p_p2.add_run('CORE 2: Zero-Trust Cyber Shield (The "Protect" Perimeter)')
    r_p2a.font.bold = True
    r_p2a.font.size = Pt(10)
    r_p2a.font.color.rgb = GOLD

    p_p2_body = cell_left.add_paragraph()
    p_p2_body.paragraph_format.line_spacing = 1.0
    p_p2_body.paragraph_format.space_after = Pt(4)
    p_p2_body.add_run('• Behavioral Triangulation Matrix: ').font.bold = True
    p_p2_body.runs[0].font.size = Pt(9)
    r2b = p_p2_body.add_run('Replaces archaic binary logic with sub-millisecond evaluation of 7 high-fidelity intent signals (Cryptographic Device State, Action Velocity, OTP Coercion Vectors).\n')
    r2b.font.size = Pt(9)
    p_p2_body.add_run('• Proportionate Friction Engine: ').font.bold = True
    p_p2_body.runs[2].font.size = Pt(9)
    r2c = p_p2_body.add_run('Dynamically instantiates proportionate interventions: Silent Execution (Low Risk), Cryptographic Cool-Off (Medium Risk), or Hard Block (High Risk).\n')
    r2c.font.size = Pt(9)
    p_p2_body.add_run('• Radical Explainability: ').font.bold = True
    p_p2_body.runs[4].font.size = Pt(9)
    r2d = p_p2_body.add_run('100% transparency on intervention logic. The user sees the exact behavioral anomaly that triggered the shield, fostering absolute confidence.')
    r2d.font.size = Pt(9)

    # Right Cell: Image
    img_path = r"C:\Users\Lenovo\.gemini\antigravity\brain\fbce10fe-b501-4bad-a99f-73b044a0295f\wealth_architecture_1778122866589.png"
    if os.path.exists(img_path):
        p_img = cell_right.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.add_run().add_picture(img_path, width=Inches(2.8))
        
        cap = cell_right.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        rcap = cap.add_run("Fig 1. High-Level SecureWealth Twin Conceptual Blueprint mapping intelligence and perimeter defense systems.")
        rcap.font.italic = True
        rcap.font.size = Pt(7.5)
        rcap.font.color.rgb = DARK

    # 3. ENGINEERING THE FOUNDATION
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(2)
    hr3 = h3.add_run('III. QUANTUM-AGILE PRODUCTION ARCHITECTURE')
    hr3.font.bold = True
    hr3.font.size = Pt(11)
    hr3.font.color.rgb = GREEN

    tech_p = doc.add_paragraph()
    tech_p.paragraph_format.line_spacing = 1.0
    tech_p.paragraph_format.space_after = Pt(6)
    
    t_runs = [
        ("• Immersive Frontend: ", "React Native paired with TypeScript, driving a frictionless, native iOS and Android presence with sub-second render pipelines.\n"),
        ("• Event-Driven Orchestration: ", "Java Spring Boot and FastAPI microservices decoupled via Apache Kafka, executing extreme-scale event streaming for instant anomaly detection.\n"),
        ("• Zero-Exposure Intelligence: ", "Snowflake Cortex (Mistral-7b). All AI inference executes strictly inside the bank's data residency boundary—P.I.I. never breaches the public internet.\n"),
        ("• Cryptographic Infrastructure: ", "AES-256 encryption at rest and in transit, architected with modular hooks ready for Post-Quantum Cryptographic adoption.")
    ]
    
    for bold_text, normal_text in t_runs:
        b = tech_p.add_run(bold_text)
        b.font.bold = True
        b.font.size = Pt(9.5)
        n = tech_p.add_run(normal_text)
        n.font.size = Pt(9.5)

    # 4. BUSINESS IMPACT
    h4 = doc.add_paragraph()
    hr4 = h4.add_run('IV. SYSTEMIC IMPACT & SCALE')
    hr4.font.bold = True
    hr4.font.size = Pt(11)
    hr4.font.color.rgb = GREEN
    h4.paragraph_format.space_after = Pt(2)

    impact_table = doc.add_table(rows=1, cols=3)
    impact_table.style = 'Table Grid'
    i_hdr = impact_table.rows[0].cells
    
    col1 = i_hdr[0]
    col2 = i_hdr[1]
    col3 = i_hdr[2]
    
    def fill_impact(cell, title, desc):
        p = cell.paragraphs[0]
        p.paragraph_format.space_after = Pt(2)
        r1 = p.add_run(title + "\n")
        r1.font.bold = True
        r1.font.color.rgb = GOLD
        r1.font.size = Pt(10)
        
        r2 = p.add_run(desc)
        r2.font.size = Pt(8.5)
    
    fill_impact(col1, "100% Data Sovereignty", "Compliance with DPDP Act 2023. LLM processing remains fully internalized, eliminating 3rd-party data leaks.")
    fill_impact(col2, "Omni-Generational Impact", "Guides young professionals via AI nudges, whilst throwing an impenetrable shield over senior citizens' life savings.")
    fill_impact(col3, "Infinite Scalability", "Microservice + Snowflake architecture scales from 1,000 to 10M concurrent users with zero latency degradation.")

    doc.save('Concept_Note_Premium.docx')

create_advanced_concept_note()
print("Premium Word document generated.")
