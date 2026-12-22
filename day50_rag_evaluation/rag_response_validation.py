
def validate_response(answer, min_words=5):
    errors = []
    if not answer.strip():
        errors.append("Answer is empty.")
    words = answer.split()
    if len(words) < min_words:
        errors.append("Answer is too short.")
    if not any(char.isalpha() for char in answer):
        errors.append("Answer contains no alphabetic text.")
    return {
        "valid": len(errors) == 0,
        "word_count": len(words),
        "errors": errors
    }
answers = [
    "Python is a popular programming language.",
    "",
    "Hello"
]
for answer in answers:
    result = validate_response(answer)
    print("\nAnswer:", repr(answer))
    print("Valid:", result["valid"])
    print("Word Count:", result["word_count"])
    print("Errors:", result["errors"])
# Test cases
assert validate_response(
    "Python is a popular programming language."
)["valid"]
assert not validate_response("")["valid"]
assert not validate_response("Hello")["valid"]
print("\nAll test cases passed.")
