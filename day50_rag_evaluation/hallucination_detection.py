
import re
def normalize(text):
    return re.findall(r"\b[a-z0-9]+\b", text.lower())
def detect_hallucination(context, answer):
    context_words = set(normalize(context))
    sentences = re.split(r"[.!?]+", answer)
    results = []
    for sentence in sentences:
        words = normalize(sentence)
        if not words:
            continue
        unsupported = [
            word for word in words
            if word not in context_words
        ]
        results.append({
            "sentence": sentence.strip(),
            "unsupported_words": unsupported,
            "possible_hallucination": bool(unsupported)
        })
    return results
context = (
    "Python is a programming language. "
    "Python is used for machine learning."
)
answer = (
    "Python is a programming language. "
    "Python is used for space exploration."
)
results = detect_hallucination(context, answer)
for result in results:
    print("\nSentence:", result["sentence"])
    print("Unsupported words:", result["unsupported_words"])
    print("Possible hallucination:",
          result["possible_hallucination"])
# Test cases
assert len(results) == 2
assert results[0]["possible_hallucination"] is False
assert results[1]["possible_hallucination"] is True
print("\nAll test cases passed.")
