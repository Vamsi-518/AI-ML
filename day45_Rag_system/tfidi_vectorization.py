from sklearn.feature_extraction.text import TfidfVectorizer

documents = [
    "Python is a programming language",
    "Python is used in machine learning",
    "Machine learning uses data"
]
vectorizer = TfidfVectorizer()
vectors = vectorizer.fit_transform(documents)
print("Vocabulary:")
print(vectorizer.get_feature_names_out())
print("\nTF-IDF Values:")
print(vectors.toarray())