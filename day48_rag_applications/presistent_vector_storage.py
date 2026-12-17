import chromadb
client = chromadb.PersistentClient(
    path="./persistent_database"
)
collection = client.get_or_create_collection(
    name="permanent_documents"
)
documents = [
    "Python supports artificial intelligence",
    "RAG combines retrieval and generation",
    "Vector databases store embeddings"
]
ids = ["1", "2", "3"]
existing_ids = set(
    collection.get()["ids"]
)
for doc_id, document in zip(ids, documents):
    if doc_id not in existing_ids:
        collection.add(
            ids=[doc_id],
            documents=[document]
        )
print("Persistent storage completed.")
print("Stored documents:", collection.count())