
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
documents = [
    "Python programming and software development.",
    "Machine learning and artificial intelligence.",
    "Python data science and machine learning.",
    "Database management and SQL."
]
query = "Python machine learning"
def rank_documents(query, documents):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(
        documents + [query]
    )
    scores = cosine_similarity(
        vectors[-1], vectors[:-1]
    )[0]
    ranking = sorted(
        enumerate(scores),
        key=lambda item: item[1],
        reverse=True
    )
    return ranking
ranking = rank_documents(query, documents)
print("Document Ranking")
for rank, (index, score) in enumerate(ranking, 1):
    print("\nRank:", rank)
    print("Document:", documents[index])
    print("Score:", round(score, 3))
# Test cases
assert len(ranking) == len(documents)
assert ranking[0][1] >= ranking[-1][1]
print("\nAll test cases passed.")
