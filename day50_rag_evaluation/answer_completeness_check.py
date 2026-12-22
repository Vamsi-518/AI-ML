
def check_completeness(answer, required_keywords):
    answer_words = set(answer.lower().split())
    matched = [
        word for word in required_keywords
        if word.lower() in answer_words
    ]
    missing = [
        word for word in required_keywords
        if word.lower() not in answer_words
    ]
    score = (
        len(matched) / len(required_keywords) * 100
        if required_keywords else 100
    )
    return score, matched, missing
answer = (
    "Python supports machine learning "
    "and artificial intelligence."
)
required = [
    "Python",
    "machine",
    "learning",
    "artificial",
    "intelligence",
    "database"
]
score, matched, missing = check_completeness(
    answer, required
)
print("Completeness:", round(score, 2), "%")
print("Matched Keywords:", matched)
print("Missing Keywords:", missing)
# Test cases
assert score > 0
assert "database" in missing
assert check_completeness("Python", []) [0] == 100
print("\nAll test cases passed.")

