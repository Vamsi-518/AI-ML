
from sklearn.feature_extraction.text import TfidfVectorizer
class EmbeddingCache:
    def __init__(self):
        self.vectorizer = TfidfVectorizer()
        self.cache = {}
        self.fitted = False
    def fit(self, documents):
        self.vectorizer.fit(documents)
        self.fitted = True
    def get_embedding(self, text):
        if not self.fitted:
            raise ValueError("Fit the vectorizer first")
        if text not in self.cache:
            self.cache[text] = self.vectorizer.transform([text])
        return self.cache[text]
    def clear_cache(self):
        self.cache.clear()
if __name__ == "__main__":
    documents = [
        "Python programming language",
        "Machine learning with Python",
        "Retrieval augmented generation"
    ]
    cache = EmbeddingCache()
    cache.fit(documents)
    text = "Python programming language"
    first = cache.get_embedding(text)
    second = cache.get_embedding(text)
    print("Embedding shape:", first.shape)
    print("Cache entries:", len(cache.cache))
    print("Cached result reused:", first is second)
    # Test cases
    assert first.shape[0] == 1
    assert len(cache.cache) == 1
    assert first is second
    cache.clear_cache()
    assert len(cache.cache) == 0
    print("All test cases passed!")
