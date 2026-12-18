import chromadb
from pypdf import PdfReader
import os
client = chromadb.PersistentClient(
    path="./pdf_database"
)
collection = client.get_or_create_collection(
    name="pdf_documents"
)
def extract_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text
def store_pdf(file_path):
    text = extract_pdf(file_path)
    if not text.strip():
        print("No extractable text found.")
        return
    collection.upsert(
        ids=[os.path.basename(file_path)],
        documents=[text]
    )
    print("PDF stored successfully.")
if __name__ == "__main__":
    pdf_path = input("Enter PDF file path: ")

    if os.path.exists(pdf_path):
        store_pdf(pdf_path)
    else:
        print("PDF file not found.")