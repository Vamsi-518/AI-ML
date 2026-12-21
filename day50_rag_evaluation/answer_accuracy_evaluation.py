
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def evaluate_answer(expected, generated):
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform(
        [expected, generated]
    )
    score = cosine_similarity(
        vectors[0:1], vectors[1:2]
    )[0][0]
    return score
expected = "Python is a programming language."
generated = "Python is a popular programming language."
score = evaluate_answer(expected, generated)
print("Expected Answer:", expected)
print("Generated Answer:", generated)
print("Accuracy Similarity:", round(score, 2))
if score >= 0.5:
    print("Result: Similar answers")
else:
    print("Result: Answers need review")
# Test cases
test_cases = [
    (
        "Python is a programming language.",
        "Python is a programming language."
    ),
    (
        "Machine learning uses data.",
        "Machine learning uses data to learn patterns."
    ),
    (
        "Python programming",
        "Database management"
    )
]
print("\nTest Cases")
for expected, generated in test_cases:
    result = evaluate_answer(expected, generated)
    print(round(result, 2))
