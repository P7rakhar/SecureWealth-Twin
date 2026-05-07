import sys
import os
import matplotlib.pyplot as plt
import matplotlib.patches as patches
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

def generate_diagram():
    fig, ax = plt.subplots(figsize=(6, 4.5), dpi=300)
    ax.axis('off')
    ax.set_xlim(0, 8)
    ax.set_ylim(0, 10)

    def draw_box(x, y, w, h, text, fc='#f8f9fa', ec='#2c3e50'):
        rect = patches.Rectangle((x, y), w, h, linewidth=1.5, edgecolor=ec, facecolor=fc, zorder=2)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h/2, text, ha='center', va='center', fontsize=8, fontweight='bold', color='#2c3e50', zorder=3)

    # Boxes
    draw_box(2.5, 8, 3, 1.2, "User Interface & Action Initiation\n(Mobile / Web)")
    draw_box(0.5, 5, 3.2, 1.8, "Digital Wealth Twin\n(Snowflake Cortex / Mistral-7b)\n• Financial Data Synthesis\n• AI-driven Recommendations")
    draw_box(4.3, 5, 3.2, 1.8, "Mandatory Protection Layer\n(Zero-Trust Engine)\n• Continuous Behavioral Triangulation\n• 7-Vector Risk Scoring")
    draw_box(2.5, 2, 3, 1.5, "Proportionate Decision Gateway\n• Low Risk (<30): Silent Allow\n• Med Risk (30-60): Warn & Delay\n• High Risk (>60): Hard Block")

    # Arrows
    arrow_props = dict(arrowstyle="->", lw=1.2, color='#34495e')
    # UI to Wealth Twin
    ax.annotate("", xy=(2, 6.8), xytext=(3, 8), arrowprops=arrow_props)
    # UI to Protection
    ax.annotate("", xy=(6, 6.8), xytext=(5, 8), arrowprops=arrow_props)
    # Twin to Decision
    ax.annotate("", xy=(3, 3.5), xytext=(2, 5), arrowprops=arrow_props)
    # Protection to Decision
    ax.annotate("", xy=(5, 3.5), xytext=(6, 5), arrowprops=arrow_props)
    # Protection and Twin communication
    ax.annotate("", xy=(4.3, 5.9), xytext=(3.7, 5.9), arrowprops=dict(arrowstyle="<->", lw=1, ls="--", color='#7f8c8d'))
    ax.text(4, 6.1, "Context Sync", ha='center', fontsize=6, color='#7f8c8d')

    plt.tight_layout()
    plt.savefig('academic_architecture.png', bbox_inches='tight')
    plt.close()

def create_academic_concept_note():
    doc = Document()

    for section in doc.sections:
        section.top_margin = Inches(0.4)
        section.bottom_margin = Inches(0.4)
        section.left_margin = Inches(0.4)
        section.right_margin = Inches(0.4)

    GREEN = RGBColor(0, 90, 49)
    DARK = RGBColor(15, 23, 42)

    # TITLE
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    tr = title.add_run('SECUREWEALTH TWIN: A Novel Framework for AI-Driven Wealth Intelligence and Zero-Trust Fraud Mitigation')
    tr.font.size = Pt(16)
    tr.font.bold = True
    tr.font.color.rgb = GREEN

    team = doc.add_paragraph()
    team.alignment = WD_ALIGN_PARAGRAPH.CENTER
    team.paragraph_format.space_after = Pt(10)
    tmr = team.add_run('Proposed by Team 28: Prakhar Chandra, Aman Pal, Anmol Middha, Pratyush Verma, Aryan Kumar, Tannu')
    tmr.font.size = Pt(9.5)
    tmr.font.italic = True

    # 1. INTRODUCTION & NOVELTY
    h1 = doc.add_paragraph()
    hr1 = h1.add_run('1. Introduction: Reimagining the Security Paradigm')
    hr1.font.bold = True
    hr1.font.size = Pt(11)
    hr1.font.color.rgb = GREEN
    h1.paragraph_format.space_after = Pt(2)

    p1 = doc.add_paragraph()
    p1.paragraph_format.line_spacing = 1.0
    p1.paragraph_format.space_after = Pt(6)
    pr1 = p1.add_run("We, Team 28, propose a paradigm shift in financial security. Traditional banking systems rely on binary, heuristic rule-engines that verify identity (via passwords and OTPs) but fail to evaluate intent. This archaic approach leaves wealth vulnerable to modern, coerced social engineering executed on known devices. To solve this, we introduce the SecureWealth Twin—an unprecedented architectural fusion that marries a proactive, AI-driven financial twin with a rigorous, continuous behavioral perimeter. Our proposed system evaluates transaction context rather than just identity, achieving a novel balance between frictionless wealth acceleration and absolute cryptographic defense.")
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

    # Left Cell: The Architecture
    p_h2 = cell_left.add_paragraph()
    p_hr2 = p_h2.add_run('2. Our Proposed Dual-Core Symbiotic Architecture')
    p_hr2.font.bold = True
    p_hr2.font.size = Pt(11)
    p_hr2.font.color.rgb = GREEN

    # Pillar 1
    p_p1 = cell_left.add_paragraph()
    p_p1.paragraph_format.space_after = Pt(2)
    r_p1a = p_p1.add_run('Core I: Cognitive Wealth Intelligence')
    r_p1a.font.bold = True
    r_p1a.font.size = Pt(10)
    
    p_p1_body = cell_left.add_paragraph()
    p_p1_body.paragraph_format.line_spacing = 1.0
    p_p1_body.paragraph_format.space_after = Pt(6)
    r1b = p_p1_body.add_run('Unlike standard aggregation tools, our system deploys Mistral-7b atop Snowflake Cortex to execute multi-dimensional scenario modeling. We architected it to synthesize fragmented institutional footprints into a singular profile, autonomously generating predictive SIP strategies and algorithmic tax-optimization trajectories without exposing PII to external APIs.')
    r1b.font.size = Pt(9)

    # Pillar 2
    p_p2 = cell_left.add_paragraph()
    p_p2.paragraph_format.space_after = Pt(2)
    r_p2a = p_p2.add_run('Core II: Zero-Trust Cyber Shield')
    r_p2a.font.bold = True
    r_p2a.font.size = Pt(10)

    p_p2_body = cell_left.add_paragraph()
    p_p2_body.paragraph_format.line_spacing = 1.0
    p_p2_body.paragraph_format.space_after = Pt(4)
    r2b = p_p2_body.add_run('We introduce a Behavioral Triangulation Matrix that evaluates 7 high-fidelity intent signals (e.g., cryptographic device state, velocity of action, and coercion patterns). Rather than blind blocking, our engine dictates proportionate friction—Silent Execution, Cryptographic Cool-Off, or Hard Block—featuring 100% explainability to the end user.')
    r2b.font.size = Pt(9)

    # Right Cell: Academic Image
    img_path = 'academic_architecture.png'
    p_img = cell_right.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.add_run().add_picture(img_path, width=Inches(3.0))
    
    cap = cell_right.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rcap = cap.add_run("Fig 1. Proposed Architectural Framework illustrating the dual-core interaction between the intelligence matrix and the behavioral defense perimeter.")
    rcap.font.italic = True
    rcap.font.size = Pt(7.5)
    rcap.font.color.rgb = DARK

    # 3. ENGINEERING THE FOUNDATION
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(8)
    h3.paragraph_format.space_after = Pt(2)
    hr3 = h3.add_run('3. Implementation & Engineering Viability')
    hr3.font.bold = True
    hr3.font.size = Pt(11)
    hr3.font.color.rgb = GREEN

    tech_p = doc.add_paragraph()
    tech_p.paragraph_format.line_spacing = 1.0
    tech_p.paragraph_format.space_after = Pt(6)
    
    t_runs = [
        ("• Event-Driven Orchestration: ", "We engineered the backend utilizing Java Spring Boot and FastAPI microservices, decoupled via Apache Kafka to facilitate extreme-scale event streaming for sub-millisecond anomaly detection.\n"),
        ("• Zero-Exposure Intelligence: ", "By localizing all AI inference within Snowflake Cortex, we guarantee that no customer data breaches the bank's residency boundary, ensuring native DPDP Act 2023 compliance.\n"),
        ("• Future-Proof Cryptography: ", "Our framework is secured by AES-256 encryption, purposefully designed with modular hooks ready for imminent Post-Quantum Cryptographic standard adoption.")
    ]
    
    for bold_text, normal_text in t_runs:
        b = tech_p.add_run(bold_text)
        b.font.bold = True
        b.font.size = Pt(9)
        n = tech_p.add_run(normal_text)
        n.font.size = Pt(9)

    # 4. BUSINESS IMPACT
    h4 = doc.add_paragraph()
    hr4 = h4.add_run('4. Strategic Implications for the Financial Ecosystem')
    hr4.font.bold = True
    hr4.font.size = Pt(11)
    hr4.font.color.rgb = GREEN
    h4.paragraph_format.space_after = Pt(2)
    
    p4 = doc.add_paragraph()
    p4.paragraph_format.line_spacing = 1.0
    p4.paragraph_format.space_after = Pt(6)
    pr4 = p4.add_run("Our proposition presents a scalable, production-ready solution that transcends theoretical boundaries. By eliminating 'black-box' trust deficits and bridging the gap between proactive wealth generation and robust security, Team 28 provides a comprehensive blueprint capable of scaling to 10M+ concurrent users while mitigating catastrophic social-engineering losses.")
    pr4.font.size = Pt(9.5)

    doc.save('Concept_Note_Academic.docx')

generate_diagram()
create_academic_concept_note()
print("Academic Word document generated.")
