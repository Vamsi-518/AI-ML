def relevance_score(question, answer):
    question_words = set(question.lower().split())
    answer_words = set(answer.lower().split())
    if not question_words:
        return 0
    matching_words = question_words.intersection(answer_words)
    score = len(matching_words) / len(question_words)
    return score * 100
question = input("Enter question: ")
answer = input("Enter answer: ")
score = relevance_score(question, answer)
print("\nAnswer Relevance:", round(score, 2), "%")
if score >= 70:
    print("Good keyword relevance.")
else:
    print("Low keyword relevance.")