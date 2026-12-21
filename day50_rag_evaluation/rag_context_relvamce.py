
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def context_relevance(question, documents):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(
        [question] + documents
    )
    scores = cosine_similarity(
        vectors[0:1], vectors[1:]
    )[0]
    return scores
question = "What is Python programming?"
documents = [
    "Python is a popular programming language.",
    "Machine learning uses algorithms.",
    "Python supports object oriented programming.",
    "Database systems store information."
]
scores = context_relevance(question, documents)
for document, score in zip(documents, scores):
    print("\nDocument:", document)
    print("Relevance:", round(score, 3))
    if score >= 0.2:
        print("Relevant")
    else:
        print("Less relevant")
# Test case
assert len(scores) == 4
assert all(0 <= score <= 1 for score in scores)
print("\nAll test cases passed.")
