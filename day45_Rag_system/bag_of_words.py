from sklearn.feature_extraction.text import CountVectorizer

documents = [
    "Python is easy",
    "Python is powerful",
    "Machine learning uses Python"
]

vectorizer = CountVectorizer()
vectors = vectorizer.fit_transform(documents)
print("Vocabulary:")
print(vectorizer.get_feature_names_out())
print("\nWord Frequency:")
print(vectors.toarray())