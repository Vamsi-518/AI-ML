import chromadb
client = chromadb.PersistentClient(
    path="./chroma_database"
)
collection = client.get_or_create_collection(
    name="rag_documents"
)
documents = [
    "Python is a programming language",
    "Machine learning is a branch of AI",
    "Deep learning uses neural networks"
]
collection.add(
    ids=["doc1", "doc2", "doc3"],
    documents=documents
)
print("Documents stored in ChromaDB.")
print("Total documents:", collection.count())