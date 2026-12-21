
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def semantic_similarity(answer1, answer2):
    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2)
    )
    vectors = vectorizer.fit_transform(
        [answer1, answer2]
    )
    score = cosine_similarity(
        vectors[0:1], vectors[1:2]
    )[0][0]
    return score
answer1 = "Machine learning helps computers learn from data."
answer2 = "Computers use data to learn through machine learning."
score = semantic_similarity(answer1, answer2)
print("Answer 1:", answer1)
print("Answer 2:", answer2)
print("Similarity Score:", round(score, 3))
assert semantic_similarity("Python language", "Python language") > 0.99
assert semantic_similarity("Python language", "Database systems") == 0
print("\nAll test cases passed.")
