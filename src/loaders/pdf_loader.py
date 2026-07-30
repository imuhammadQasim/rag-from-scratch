from pypdf import PdfReader
from pathlib import Path

file_path = Path(__file__).parent.parent.parent / "data" / "resume.pdf"

reader = PdfReader(file_path)

text = ""

for page in reader.pages:
    text += page.extract_text()

print(text)