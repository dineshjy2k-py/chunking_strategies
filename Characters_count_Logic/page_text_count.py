from pypdf import PdfReader

pdf_path = r"C:\Python_Workouts\AI_Projects\customer_datasets\pdf1page_doc.pdf"

reader = PdfReader(pdf_path)

total_text = ""

for page in reader.pages:
    page_text = page.extract_text() or ""
    total_text += page_text

print("Total number of pages:", len(reader.pages))
print("Total number of characters:", len(total_text))