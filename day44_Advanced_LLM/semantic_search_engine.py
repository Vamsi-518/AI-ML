
import math
import re
from collections import Counter
class SemanticSearchEngine:
    def __init__(self):
        self.documents = []
        self.vocabulary = set()
        self.idf = {}
    def tokenize(self, text):
        return re.findall(r"\b\w+\b", text.lower())
    def add_documents(self, documents):
        self.documents = documents
        for doc in documents:
            self.vocabulary.update(self.tokenize(doc))
        total = len(documents)
        for word in self.vocabulary:
            document_count = sum(
                word in self.tokenize(doc)
                for doc in documents
            )
            self.idf[word] = math.log(
                (total + 1) / (document_count + 1)
            ) + 1
    def vectorize(self, text):
        words = self.tokenize(text)
        counts = Counter(words)
        vector = {}
        for word, count in counts.items():
            vector[word] = count * self.idf.get(word, 0)
        return vector
    def cosine_similarity(self, vector1, vector2):
        common = set(vector1) & set(vector2)
        dot = sum(
            vector1[word] * vector2[word]
            for word in common
        )
        norm1 = math.sqrt(sum(v*v for v in vector1.values()))
        norm2 = math.sqrt(sum(v*v for v in vector2.values()))
        if norm1 == 0 or norm2 == 0:
            return 0
        return dot / (norm1 * norm2)
    def search(self, query):
        query_vector = self.vectorize(query)
        results = []
        for doc in self.documents:
            doc_vector = self.vectorize(doc)
            score = self.cosine_similarity(
                query_vector,
                doc_vector
            )
            results.append((doc, score))
        return sorted(
            results,
            key=lambda x: x[1],
            reverse=True
        )
documents = [
    "Python is used for machine learning",
    "Deep learning uses neural networks",
    "Natural language processing analyzes text",
    "Artificial intelligence develops smart systems",
    "Python is useful for data science"
]
engine = SemanticSearchEngine()
engine.add_documents(documents)
query = input("Enter search query: ")
for document, score in engine.search(query):
    print(f"{score:.4f} - {document}")
