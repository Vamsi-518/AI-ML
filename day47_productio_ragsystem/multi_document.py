documents = [
    "Python is a popular programming language.",
    "Python is used in artificial intelligence.",
    "Machine learning is a branch of AI.",
    "Deep learning uses neural networks."
]
def answer_question(question, documents):
    question_words = set(question.lower().split())
    ranked = []
    for document in documents:
        words = set(document.lower().split())
        score = len(question_words.intersection(words))
        if score > 0:
            ranked.append((document, score))
    ranked.sort(key=lambda x: x[1], reverse=True)
    return [item[0] for item in ranked[:3]]
question = input("Ask a question: ")
answers = answer_question(question, documents)
print("\nRelevant Information:")
if answers:
    for answer in answers:
        print("-", answer)
else:
    print("No relevant information found.")