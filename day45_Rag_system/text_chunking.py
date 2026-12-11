text = """
Python is a programming language.
Machine learning uses data.
Artificial intelligence makes machines intelligent.
Deep learning uses neural networks.
"""
words = text.split()
chunk_size = 5
for i in range(0, len(words), chunk_size):
    chunk = words[i:i + chunk_size]
    print("Chunk:", " ".join(chunk))