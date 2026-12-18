import chromadb

client = chromadb.PersistentClient(
    path="./complete_rag_database"
)

collection = client.get_or_create_collection(
    name="complete_rag"
)

documents = [
    "Python is widely used in artificial intelligence.",
    "Machine learning helps computers learn from data.",
    "Deep learning uses neural networks.",
    "RAG retrieves information from external documents.",
    "ChromaDB stores and searches document embeddings."
]
collection.upsert(
    ids=["1", "2", "3", "4", "5"],
    documents=documents
)
def retrieve_documents(query):
    results = collection.query(
        query_texts=[query],
        n_results=3
    )
    return results["documents"][0]
def build_context(documents):
    return "\n".join(documents)
def generate_response(context):
    if not context:
        return "No relevant information found."
    return "Retrieved information:\n" + context
def rag_pipeline(query):
    retrieved = retrieve_documents(query)
    context = build_context(retrieved)
    return generate_response(context)
while True:
    question = input("\nAsk a question (exit to stop): ")
    if question.lower() == "exit":
        break
    response = rag_pipeline(question)
    print("\nRAG Response:")
    print(response)