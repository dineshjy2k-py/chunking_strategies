from langchain_text_splitters import RecursiveCharacterTextSplitter

from pypdf import PdfReader

pdf_path = r"C:\Python_Workouts\AI_Projects\customer_datasets\simple.pdf"

reader = PdfReader(pdf_path)

text = "\n".join(page.extract_text() or "" for page in reader.pages)

splitter = RecursiveCharacterTextSplitter(
    chunk_size=120,
    chunk_overlap=20
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks, 1):
    print(f"Chunk {i}")
    print(chunk)
    print("------")