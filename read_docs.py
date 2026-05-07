import zipfile
import xml.etree.ElementTree as ET
import os

def read_docx(file_path):
    try:
        with zipfile.ZipFile(file_path, 'r') as docx:
            xml_content = docx.read('word/document.xml')
            tree = ET.fromstring(xml_content)
            # Find all text nodes
            namespaces = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
            texts = tree.findall('.//w:t', namespaces)
            return '\n'.join([t.text for t in texts if t.text])
    except Exception as e:
        return f"Error reading {file_path}: {e}"

def read_pptx(file_path):
    try:
        text_content = []
        with zipfile.ZipFile(file_path, 'r') as pptx:
            slide_files = [f for f in pptx.namelist() if f.startswith('ppt/slides/slide') and f.endswith('.xml')]
            slide_files.sort(key=lambda x: int(x.split('slide')[1].split('.xml')[0]))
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
    r"c:\Users\Lenovo\Downloads\PSBs Hackathon Series - 2026 Problem Statement  Cyber Security & Fraud in Wealth Management.docx",
    r"c:\Users\Lenovo\Downloads\DigitalWealthTwin (1).pptx",
    r"c:\Users\Lenovo\Downloads\Hackathon.pptx"
]

with open('extracted_texts.txt', 'w', encoding='utf-8') as f:
    for file in files:
        f.write(f"\n\n====================\nFILE: {file}\n====================\n")
        if file.endswith('.docx'):
            f.write(read_docx(file))
        elif file.endswith('.pptx'):
            f.write(read_pptx(file))

print("Extraction complete. Check extracted_texts.txt")
