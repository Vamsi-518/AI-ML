text = "I love python and I love machine learning"
words = text.split()
target = "love"
for i in range(len(words) - 1):
    if words[i] == target:
        print("Next word:", words[i+1])