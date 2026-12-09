import re
from collections import Counter
class DocumentQA:
    def __init__(self):
        self.documents = []
        self.index = {}
    def preprocess(self, text):
        return re.findall(r"\b\w+\b", text.lower())
    def add_document(self, text):
        sentences = re.split(r"[.!?]+", text)
        for sentence in sentences:
            if sentence.strip():
                self.documents.append(sentence.strip())
    def build_index(self):
        for sentence in self.documents:
            words = self.preprocess(sentence)
            for word in set(words):
                self.index.setdefault(word, []).append(sentence)
    def answer(self, question):
        query_words = set(self.preprocess(question))
        scores = Counter()
        for word in query_words:
            for sentence in self.index.get(word, []):
                scores[sentence] += 1
        if not scores:
            return "No relevant information found."
        best_sentence = scores.most_common(1)[0][0]
        return best_sentence
document = """
Python is a programming language.
Python is widely used in artificial intelligence.
Machine learning helps computers learn from data.
Deep learning uses neural networks.
Natural language processing works with human language.
"""
qa = DocumentQA()
qa.add_document(document)
qa.build_index()
while True:
    question = input("\nAsk a question (exit to stop): ")
    if question.lower() == "exit":
        break
    print("Answer:", qa.answer(question))
