from pypdf import PdfReader

pdf_path = r"C:\Python_Workouts\AI_Projects\customer_datasets\pdf1page_doc.pdf"

reader = PdfReader(pdf_path)

total_text = ""

for page in reader.pages:
    page_text = page.extract_text() or ""
    total_text += page_text

chunk_size = 1000
overlap = 50

chunks = []

step = chunk_size - overlap

for i in range(0, len(total_text), step):
    chunk = total_text[i:i + chunk_size]
    chunks.append(chunk)

    if i + chunk_size >= len(total_text):
        break

print("Total characters:", len(total_text))
print("Total chunks:", len(chunks))

for index, chunk in enumerate(chunks, start=1):
    print(f"\nChunk {index}: {len(chunk)} characters")
    print(chunk)