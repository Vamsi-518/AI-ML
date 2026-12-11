documents = [
    "Python is a programming language",
    "Machine learning uses data",
    "Artificial intelligence uses machines"
]
search_word = "Python"
for document in documents:
    if search_word.lower() in document.lower():
        print("Found:", document)