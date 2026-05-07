from bs4 import BeautifulSoup

file_path = r"c:\Users\Lenovo\Downloads\SecureWealth Twin\SecureWealth_Twin_Team28_Updated.html"
with open(file_path, "r", encoding="utf-8") as f:
    html_content = f.read()

soup = BeautifulSoup(html_content, 'html.parser')

slides = soup.find_all('div', class_='slide')
total = len(slides)

for idx, slide in enumerate(slides):
    # Re-index the ID to be strictly sequential
    slide['id'] = f'slide-{idx + 1}'
    
    # Update slide numbers in the footer or slide-no areas
    slide_no = slide.find('div', class_='slide-no')
    if slide_no:
        slide_no.string = f"{idx+1:02d} / {total:02d}"
        
    footer_page = slide.find('div', class_='footer-page')
    if footer_page:
        footer_page.string = f"{idx+1:02d} / {total:02d}"

# Fix the initial slide counter
counter = soup.find('div', id='slide-counter')
if counter:
    counter.string = f"1 / {total}"

with open(file_path, "w", encoding="utf-8") as f:
    f.write(str(soup))

print("Fixed slide IDs and counter.")
