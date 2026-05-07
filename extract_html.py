from bs4 import BeautifulSoup

with open(r"c:\Users\Lenovo\Downloads\PSB_SecureWealth_Twin_Team28.html", "r", encoding="utf-8") as f:
    soup = BeautifulSoup(f.read(), "html.parser")
    
with open("extracted_html.txt", "w", encoding="utf-8") as out_f:
    out_f.write(soup.get_text(separator="\n", strip=True))
print("Done.")
