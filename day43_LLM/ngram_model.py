text = "I love python programming"
words = text.split()
n = 2
ngrams = []
for i in range(len(words) - n + 1):
    ngrams.append(words[i:i+n])
print("Bigram Model:")
for item in ngrams:
    print(item)