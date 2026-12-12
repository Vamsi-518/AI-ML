from sklearn.feature_extraction.text import TfidfVectorizer
texts = [
    "Artificial intelligence",
    "Machine learning",
    "Python programming"
]
model = TfidfVectorizer()
embeddings = model.fit_transform(texts)
for text, vector in zip(texts, embeddings.toarray()):
    print("\nText:", text)
    print("Vector:", vector)