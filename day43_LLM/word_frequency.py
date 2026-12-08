from collections import Counter
text = "python is easy python is powerful"
words = text.split()
frequency = Counter(words)
print("Word Frequency:")
for word, count in frequency.items():
    print(word, ":", count)