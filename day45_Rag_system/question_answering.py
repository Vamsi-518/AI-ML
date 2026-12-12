context = """
Python is a programming language.
Python supports object-oriented programming.
Python is used in artificial intelligence.
"""
question = "What is Python?"
sentences = context.split(".")
keywords = question.lower().replace("?", "").split()
for sentence in sentences:
    if any(word in sentence.lower().split() for word in keywords):
        print("Answer:", sentence.strip())