from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

documents = [
    "Python is used for programming.",
    "Machine learning is a branch of AI.",
    "Python is widely used in machine learning.",
    "Deep learning uses neural networks.",
    "Python supports data analysis."
]
query = input("Enter query: ")
vectorizer = TfidfVectorizer()
matrix = vectorizer.fit_transform(documents)
query_vector = vectorizer.transform([query])
scores = cosine_similarity(
    query_vector,
    matrix
)[0]
ranked_documents = sorted(
    zip(documents, scores),
    key=lambda item: item[1],
    reverse=True
)
print("\nReranked Documents:")
for rank, (document, score) in enumerate(
    ranked_documents, start=1
):
    print(
        f"Rank {rank}: {document} | Score: {score:.3f}"
    )