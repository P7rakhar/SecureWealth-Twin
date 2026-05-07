from bs4 import BeautifulSoup
import re

file_path = r"c:\Users\Lenovo\Downloads\PSB_SecureWealth_Twin_Team28.html"
with open(file_path, "r", encoding="utf-8") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')

# 1. Update Title
if soup.title:
    soup.title.string = soup.title.string.replace("PSB ", "")

# 2. Remove the 10th slide
slides = soup.find_all('div', class_='slide')
if len(slides) >= 10:
    slide_to_remove = slides[9] # 0-indexed, so index 9 is the 10th slide
    slide_to_remove.decompose()
    print("Removed 10th slide.")

# 3. Update Slide Numbers and JS total
# Re-index the slides and their numbering.
# Typically there's a `<div class="slide-no">01 / 12</div>`
slides = soup.find_all('div', class_='slide')
total_slides = len(slides)
for idx, slide in enumerate(slides):
    slide_no = slide.find('div', class_='slide-no')
    if slide_no:
        slide_no.string = f"{idx+1:02d} / {total_slides:02d}"

# Update the JS `const totalSlides = 12;`
html_str = str(soup)
html_str = re.sub(r'const totalSlides = \d+;', f'const totalSlides = {total_slides};', html_str)

# 4. Global Text Replacements
replacements = {
    "PSB SecureWealth Twin": "SecureWealth Twin",
    "PSB Hackathon Series – 2026": "Hackathon Series 2026",
    "PSB Hackathon Series 2026": "Hackathon Series 2026",
    "Punjab & Sind Bank": "Modern Financial Institutions",
    "PSB": "",
    "AI-Powered Wealth Intelligence with": "A Paradigm-Shifting Cognitive Financial Twin &",
    "Zero-Trust Fraud Protection": "Zero-Trust Architecture",
    "Digital Wealth Intelligence": "Cognitive Wealth Intelligence",
    "Mandatory Protection Layer": "Zero-Trust Cyber Shield",
    "Pillar 1:": "Core I:",
    "Pillar 2:": "Core II:",
    "A Unified Approach to Wealth": "A Novel Paradigm in Financial Security",
    "The Bank's Mandate": "The Industry Mandate",
    "Our Solution": "Our Proposed Architecture",
    "Functional Prototype Architecture": "Dual-Core Symbiotic Architecture",
    "What We Built in the Hackathon": "The Live Prototype Deployment"
}

for old, new in replacements.items():
    html_str = html_str.replace(old, new)

# Fix any empty tags that might have resulted from stripping "PSB" if it was isolated
html_str = html_str.replace('<span class="accent"></span>', '')
# In Slide 1, there might be `<div class="p-letter">P</div><div class="p-letter">S</div><div class="p-letter">B</div>`
# Let's clean up any weird leftover formatting manually via regex if needed, but the user just wants the name removed.
html_str = re.sub(r'<div class="s-hero-title">[\s\S]*?</div>', 
                  r'<div class="s-hero-title">\n<div class="p-letter">S</div><div class="p-letter">E</div><div class="p-letter">C</div><div class="p-letter">U</div><div class="p-letter">R</div><div class="p-letter">E</div>\n<div style="font-family: \'Playfair Display\', serif; font-size: 80px; color: var(--gold); letter-spacing: 0; padding-top: 15px;">Wealth Twin</div>\n</div>', html_str, count=1)

output_path = r"c:\Users\Lenovo\Downloads\SecureWealth Twin\SecureWealth_Twin_Team28_Updated.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_str)

print("Updated presentation saved successfully.")
