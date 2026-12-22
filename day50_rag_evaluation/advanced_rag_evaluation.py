
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
def similarity(text1, text2):
    vectors = TfidfVectorizer().fit_transform(
        [text1, text2]
    )
    return cosine_similarity(
        vectors[0:1], vectors[1:2]
    )[0][0]
def evaluate_rag(
    question,
    context,
    expected_answer,
    generated_answer
):
    answer_score = similarity(
        expected_answer,
        generated_answer
    )
    context_score = similarity(
        question,
        context
    )
    word_count = len(generated_answer.split())
    response_valid = word_count >= 5
    overall_score = (
        answer_score * 0.5 +
        context_score * 0.3 +
        float(response_valid) * 0.2
    )
    return {
        "answer_similarity": answer_score,
        "context_relevance": context_score,
        "response_valid": response_valid,
        "overall_score": overall_score
    }
question = "What is Python?"
context = (
    "Python is a programming language "
    "used in software development."
)
expected = "Python is a popular programming language."
generated = (
    "Python is a programming language "
    "used for software development."
)
result = evaluate_rag(
    question,
    context,
    expected,
    generated
)
for key, value in result.items():
    if isinstance(value, float):
        print(key, ":", round(value, 3))
    else:
        print(key, ":", value)
# Test cases
assert 0 <= result["answer_similarity"] <= 1
assert 0 <= result["context_relevance"] <= 1
assert result["response_valid"] is True
assert 0 <= result["overall_score"] <= 1
print("\nAll test cases passed.")
