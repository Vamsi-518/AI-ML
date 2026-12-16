def check_faithfulness(context, answer):
    context_words = set(context.lower().split())
    answer_words = set(answer.lower().split())
    if not answer_words:
        return 0
    supported_words = answer_words.intersection(context_words)
    score = len(supported_words) / len(answer_words)
    return score * 100
context = """
Python is a programming language.
Python supports machine learning.
"""
answer = input("Enter generated answer: ")
score = check_faithfulness(context, answer)
print("\nFaithfulness Score:", round(score, 2), "%")
if score >= 70:
    print("Answer has good word-level context overlap.")
else:
    print("Answer needs further verification.")