import zipfile
import xml.etree.ElementTree as ET
import re

def read_pptx(file_path):
    try:
        text_content = []
        with zipfile.ZipFile(file_path, 'r') as pptx:
            slide_files = [f for f in pptx.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')]
            namespaces = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
            for slide_file in slide_files:
                xml_content = pptx.read(slide_file)
                tree = ET.fromstring(xml_content)
                texts = tree.findall('.//a:t', namespaces)
                slide_text = '\n'.join([t.text for t in texts if t.text])
                if slide_text:
                    text_content.append(f"--- Slide {slide_file} ---\n{slide_text}")
        return '\n'.join(text_content)
    except Exception as e:
        return f"Error reading {file_path}: {e}"

files = [
    r"c:\Users\Lenovo\Downloads\DigitalWealthTwin (1).pptx",
    r"c:\Users\Lenovo\Downloads\Hackathon.pptx"
]

with open('extracted_texts_pptx.txt', 'w', encoding='utf-8') as f:
    for file in files:
        f.write(f"\n\n====================\nFILE: {file}\n====================\n")
        f.write(read_pptx(file))

print("Extraction complete.")
