from langchain_text_splitters import RecursiveCharacterTextSplitter

from pypdf import PdfReader

pdf_path = r"C:\Python_Workouts\AI_Projects\customer_datasets\Recursive_Chunking.pdf"

reader = PdfReader(pdf_path)

##########################################################################
### STEP 1: Extract text from the PDF
###########################################################################

print("Total pages:", len(reader.pages))

page = reader.pages[0]

text = page.extract_text()

#print(text)

###########################################################################
## STEP 2: Extract text from pdf using recursive chunking method 
###########################################################################

splitter = RecursiveCharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=10,
    separators=["\n\n", "\n", " ", ""],
    length_function=len
)

chunks = splitter.split_text(text)

print("\nTotal chunks created:", len(chunks))

for i, chunk in enumerate(chunks, start=1):
    print(f"\nCHUNK {i}")
    print(chunk)
    print("Character count:", len(chunk))
    print("-" * 40)