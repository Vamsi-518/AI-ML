import chromadb
client = chromadb.PersistentClient(
    path="./chatbot_database"
)
collection = client.get_or_create_collection(
    name="chatbot_documents"
)
documents = [
    "Python is a programming language.",
    "Machine learning is a subset of AI.",
    "RAG combines retrieval and generation.",
    "Vector databases store vector representations."
]
collection.upsert(
    ids=["1", "2", "3", "4"],
    documents=documents
)
def chatbot(question):
    results = collection.query(
        query_texts=[question],
        n_results=2
    )
    context = results["documents"][0]
    if not context:
        return "No relevant information found."
    return "\n".join(context)
while True:
    question = input("\nYou: ")
    if question.lower() == "exit":
        break
    print("\nBot:", chatbot(question))