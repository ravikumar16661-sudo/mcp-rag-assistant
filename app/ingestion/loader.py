from pypdf import PdfReader

from app.config import PDF_PATH

reader = PdfReader(PDF_PATH)

print(f"Number of pages: {len(reader.pages)}")

text = ""

for page in reader.pages:
    text += page.extract_text()

print(text[:1000])