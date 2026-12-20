
import chromadb
client = chromadb.PersistentClient(
    path="./metadata_database"
)
collection = client.get_or_create_collection(
    name="courses"
)
collection.upsert(
    ids=["1", "2", "3"],
    documents=[
        "Python programming",
        "Machine learning",
        "Web development"
    ],
    embeddings=[
        [0.1, 0.2, 0.3],
        [0.4, 0.5, 0.6],
        [0.7, 0.8, 0.9]
    ],
    metadatas=[
        {"category": "AI"},
        {"category": "AI"},
        {"category": "Web"}
    ]
)
results = collection.get(
    where={"category": "AI"}
)
print("AI Documents:")
for document in results["documents"]:
    print(document)
