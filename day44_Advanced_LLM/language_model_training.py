import re
import json
import math
from collections import defaultdict, Counter
class LanguageModelTrainer:
    def __init__(self):
        self.vocabulary = set()
        self.bigram_counts = defaultdict(Counter)
        self.context_counts = Counter()
    def tokenize(self, text):
        return re.findall(r"\b\w+\b", text.lower())
    def prepare_dataset(self, dataset):
        processed = []
        for sentence in dataset:
            words = self.tokenize(sentence)
            if words:
                processed.append(words)
                self.vocabulary.update(words)
        return processed
    def train(self, dataset):
        processed = self.prepare_dataset(dataset)
        for words in processed:
            words = ["<START>"] + words + ["<END>"]
            for i in range(len(words) - 1):
                current = words[i]
                next_word = words[i + 1]
                self.bigram_counts[current][next_word] += 1
                self.context_counts[current] += 1
        print("Training completed.")
        print("Vocabulary size:", len(self.vocabulary))
    def predict_next_word(self, word):
        word = word.lower()
        predictions = self.bigram_counts[word]
        if not predictions:
            return "No prediction available."
        total = self.context_counts[word]
        return sorted(
            [
                (next_word, count / total)
                for next_word, count in predictions.items()
            ],
            key=lambda item: item[1],
            reverse=True
        )
    def evaluate(self, sentence):
        words = ["<START>"] + self.tokenize(sentence) + ["<END>"]
        loss = 0
        count = 0
        vocabulary_size = len(self.vocabulary) + 1
        for i in range(len(words) - 1):
            current = words[i]
            next_word = words[i + 1]
            frequency = self.bigram_counts[current][next_word]
            total = self.context_counts[current]
            probability = (
                (frequency + 1) /
                (total + vocabulary_size)
            )
            loss -= math.log(probability)
            count += 1
        return math.exp(loss / count) if count else float("inf")
    def save_model(self, filename):
        model = {
            "vocabulary": sorted(self.vocabulary),
            "bigram_counts": {
                word: dict(counts)
                for word, counts in self.bigram_counts.items()
            }
        }
        with open(filename, "w") as file:
            json.dump(model, file, indent=4)
        print("Model saved:", filename)
dataset = [
    "python is easy to learn",
    "python is useful for AI",
    "machine learning uses python",
    "deep learning uses neural networks",
    "artificial intelligence uses machine learning",
    "python is popular for data science"
]
trainer = LanguageModelTrainer()
trainer.train(dataset)
print("\nNext Word Predictions:")
print(trainer.predict_next_word("python"))
print("\nModel Perplexity:")
print(trainer.evaluate("python is easy"))
trainer.save_model("trained_language_model.json")
