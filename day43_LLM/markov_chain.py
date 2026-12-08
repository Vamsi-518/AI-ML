import random
data = {
    "I": ["love", "like"],
    "love": ["python", "AI"],
    "like": ["machine", "coding"],
    "python": ["programming"],
    "AI": ["technology"]
}
word = "I"
for i in range(5):
    print(word, end=" ")
    if word not in data:
        break
    word = random.choice(data[word])