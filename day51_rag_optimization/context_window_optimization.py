
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def optimize_context(query, documents, max_words=20):
    if max_words <= 0:
        return []
    vectorizer = TfidfVectorizer()
    matrix = vectorizer.fit_transform([query] + documents)
    scores = cosine_similarity(matrix[0:1], matrix[1:])[0]
    ranked = scores.argsort()[::-1]
    selected = []
    used_words = 0
    for index in ranked:
        document = documents[index]
        word_count = len(document.split())
        if used_words + word_count <= max_words:
            selected.append(document)
            used_words += word_count
    return selected
if __name__ == "__main__":
    query = "Python machine learning"
    documents = [
        "Python supports machine learning development.",
        "Football is a popular sport.",
        "Scikit learn provides machine learning algorithms."
    ]
    result = optimize_context(query, documents, max_words=12)
    print("Optimized context:")
    for item in result:
        print("-", item)
    # Test cases
    assert len(result) > 0
    assert sum(len(x.split()) for x in result) <= 12
    assert optimize_context(query, documents, 0) == []
    print("All test cases passed!")
