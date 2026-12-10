import re
import json
import math
from collections import defaultdict, Counter
class LLMPipeline:
    def __init__(self):
        self.vocabulary = set()
        self.model = defaultdict(Counter)
        self.context_counts = Counter()
    def preprocess(self, text):
        text = text.lower()
        return re.findall(r"\b\w+\b", text)
    def prepare_dataset(self, dataset):
        processed = []
        for sentence in dataset:
            words = self.preprocess(sentence)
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
                self.model[current][next_word] += 1
                self.context_counts[current] += 1
        print("Pipeline training completed.")
    def predict(self, word):
        word = word.lower()
        predictions = self.model[word]
        if not predictions:
            return None
        return max(
            predictions,
            key=predictions.get
        )
    def generate(self, prompt, max_words=15):
        words = self.preprocess(prompt)
        if not words:
            return "Please provide a prompt."
        current = words[-1]
        for _ in range(max_words):
            next_word = self.predict(current)
            if next_word is None or next_word == "<END>":
                break
            words.append(next_word)
            current = next_word
        return " ".join(words)
    def evaluate(self, sentence):
        words = ["<START>"] + self.preprocess(sentence) + ["<END>"]
        total_loss = 0
        count = 0
        vocabulary_size = len(self.vocabulary) + 1
        for i in range(len(words) - 1):
            current = words[i]
            next_word = words[i + 1]
            frequency = self.model[current][next_word]
            total = self.context_counts[current]
            probability = (
                (frequency + 1) /
                (total + vocabulary_size)
            )
            total_loss -= math.log(probability)
            count += 1
        if count == 0:
            return float("inf")
        return math.exp(total_loss / count)
    def save_model(self, filename):
        data = {
            "vocabulary": sorted(self.vocabulary),
            "model": {
                word: dict(counts)
                for word, counts in self.model.items()
            }
        }
        with open(filename, "w") as file:
            json.dump(data, file, indent=4)
        print("Model saved successfully.")
dataset = [
    "python is a programming language",
    "python is useful for machine learning",
    "machine learning is part of artificial intelligence",
    "deep learning uses neural networks",
    "artificial intelligence is changing technology",
    "python is popular for artificial intelligence",
    "machine learning uses data to make predictions"
]
pipeline = LLMPipeline()
pipeline.train(dataset)
print("\nVocabulary:")
print(sorted(pipeline.vocabulary))
print("\nNext Word Prediction:")
print(pipeline.predict("python"))
print("\nGenerated Text:")
print(pipeline.generate("python is", 10))
print("\nModel Perplexity:")
print(round(pipeline.evaluate("python is useful"), 4))
pipeline.save_model("llm_pipeline_model.json")
