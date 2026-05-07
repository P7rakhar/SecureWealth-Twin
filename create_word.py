import sys
try:
    from docx import Document
    from docx.shared import Pt, Inches, RGBColor
    from docx.enum.text import WD_ALIGN_PARAGRAPH
except ImportError:
    print("python-docx not installed.")
    sys.exit(1)

def create_concept_note():
    doc = Document()

    # Set narrow margins (0.5 inches)
    sections = doc.sections
    for section in sections:
        section.top_margin = Inches(0.5)
        section.bottom_margin = Inches(0.5)
        section.left_margin = Inches(0.5)
        section.right_margin = Inches(0.5)

    # Colors
    GREEN = RGBColor(0, 114, 63)
    GOLD = RGBColor(245, 158, 11)
    DARK = RGBColor(13, 40, 24)

    # Add Title
    title = doc.add_heading('SecureWealth Twin', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    title.runs[0].font.color.rgb = GREEN
    title.runs[0].font.size = Pt(22)
    title.runs[0].font.bold = True

    subtitle = doc.add_paragraph('AI-Powered Wealth Intelligence with Zero-Trust Fraud Protection')
    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    subtitle_run = subtitle.runs[0]
    subtitle_run.font.color.rgb = GOLD
    subtitle_run.font.size = Pt(12)
    subtitle_run.font.bold = True

    team = doc.add_paragraph('Presented by Team 28: Prakhar Chandra, Aman Pal, Anmol Middha, Pratyush Verma, Aryan Kumar, Tannu\n')
    team.alignment = WD_ALIGN_PARAGRAPH.CENTER
    team.runs[0].font.size = Pt(9)
    team.runs[0].font.italic = True
    team.paragraph_format.space_after = Pt(2)

    def add_heading(text):
        p = doc.add_heading(text, level=1)
        run = p.runs[0]
        run.font.color.rgb = GREEN
        run.font.size = Pt(12)
        run.font.bold = True
        p.paragraph_format.space_before = Pt(6)
        p.paragraph_format.space_after = Pt(2)

    def add_paragraph(text, bold_prefix=""):
        p = doc.add_paragraph()
        if bold_prefix:
            run = p.add_run(bold_prefix)
            run.font.bold = True
            run.font.color.rgb = DARK
            run.font.size = Pt(9.5)
        
        run2 = p.add_run(text)
        run2.font.size = Pt(9.5)
        run2.font.color.rgb = DARK
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.0

    # 1. The Vision
    add_heading('1. The Vision')
    add_paragraph("Wealth fraud is a slow, coerced threat executed on the user’s own device using legitimate OTPs. Existing rule-based engines lack context, resulting in binary choices: block blindly (frustrating users) or allow silently (missing social engineering).")
    add_paragraph("SecureWealth Twin solves this dual responsibility. It goes beyond generic banking apps by merging proactive financial growth with contextual, behavioral security. We don't just secure transactions; we secure peace of mind.", "The Solution: ")

    # 2. Two-Pillar Architecture
    add_heading('2. The Two-Pillar Architecture')
    
    add_paragraph("Consolidates multi-bank accounts, property, and investments into a single unified dashboard.", "Pillar 1 - Digital Wealth Intelligence: ")
    add_paragraph("Synthesizes user profiles and financial PDFs to generate personalized, goal-based advice (e.g., SIP strategies).", "GenAI Recommendations: ")
    add_paragraph("Analyzes macroeconomic trends to provide timely portfolio rebalancing suggestions.", "Market Intelligence: ")
    
    add_paragraph("Evaluates 7 dynamic behavioral signals (Device Trust, Action Speed, Amount Anomaly) instantly.", "Pillar 2 - Mandatory Protection Layer: ")
    add_paragraph("Calculates risk to dictate action: Silent Allow (Low), Warn + Cooling-off delay (Medium), or Block (High).", "Proportionate Response: ")
    add_paragraph("Users are shown exactly why an action was delayed, building trust, not fear.", "Transparent Explainability: ")

    # 3. Production Tech Stack
    add_heading('3. Production Tech Stack')
    table = doc.add_table(rows=1, cols=3)
    table.style = 'Light Shading Accent 1'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Layer'
    hdr_cells[1].text = 'Technologies'
    hdr_cells[2].text = 'Strategic Advantage'
    
    for cell in hdr_cells:
        for paragraph in cell.paragraphs:
            for run in paragraph.runs:
                run.font.size = Pt(9)
                run.font.bold = True
                
    tech_data = [
        ('Frontend', 'React Native, TypeScript', 'Seamless native iOS and Android experience.'),
        ('Backend', 'Java Spring Boot, Kafka, FastAPI', 'Real-time event streaming via Kafka for instant fraud detection.'),
        ('Intelligence', 'Snowflake Cortex, Mistral-7b', 'Absolute data privacy. AI inference runs inside the bank boundary.'),
        ('Security', 'AES-256, Post-Quantum Crypto', 'Future-proof encryption securing data in transit and at rest.')
    ]
    
    for layer, tech, adv in tech_data:
        row_cells = table.add_row().cells
        row_cells[0].text = layer
        row_cells[1].text = tech
        row_cells[2].text = adv
        for cell in row_cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.font.size = Pt(9)
                    paragraph.paragraph_format.space_after = Pt(1)

    # 4. Impact & Metrics
    add_heading('4. Business Value & Impact')
    add_paragraph("Faster Financial Analysis vs manual review.", "10x Speed: ")
    add_paragraph("Data stays within bank boundary, complying with DPDP Act 2023.", "100% Data Privacy: ")
    add_paragraph("Grow & Protect wealth together in one seamless app.", "2-in-1 Experience: ")
    add_paragraph("Designed to handle millions of users seamlessly without infrastructure bottlenecks.", "Infinite Scalability: ")

    doc.save('Concept_Note.docx')

create_concept_note()
print("Word document generated.")
