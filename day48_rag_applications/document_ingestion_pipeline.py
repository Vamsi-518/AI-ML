import chromadb
import os
client = chromadb.PersistentClient(
    path="./ingestion_database"
)
collection = client.get_or_create_collection(
    name="ingestion_documents"
)
def clean_text(text):
    return " ".join(text.split())
def ingest_document(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        content = clean_text(file.read())
    doc_id = os.path.basename(file_path)
    collection.upsert(
        ids=[doc_id],
        documents=[content]
    )
    print("Document ingested:", doc_id)
if __name__ == "__main__":
    os.makedirs("documents", exist_ok=True)
    sample_file = "documents/sample.txt"
    if not os.path.exists(sample_file):
        with open(sample_file, "w", encoding="utf-8") as file:
            file.write("Python is widely used in artificial intelligence.")
    ingest_document(sample_file)