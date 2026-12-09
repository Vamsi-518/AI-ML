import re
import math
from collections import defaultdict, Counter
class AdvancedLanguageModel:
    def __init__(self):
        self.vocabulary = set()
        self.model = defaultdict(Counter)
        self.context_counts = Counter()
    def preprocess(self, text):
        text = text.lower()
        return re.findall(r"\b\w+\b", text)
    def train(self, dataset):
        for sentence in dataset:
            words = ["<START>", "<START>"] + self.preprocess(sentence) + ["<END>"]
            self.vocabulary.update(words)
            for i in range(2, len(words)):
                context = tuple(words[i-2:i])
                next_word = words[i]
                self.model[context][next_word] += 1
                self.context_counts[context] += 1
    def predict(self, word1, word2):
        context = (word1.lower(), word2.lower())
        predictions = self.model.get(context, Counter())
        total = sum(predictions.values())
        if total == 0:
            return []
        return [
            (word, count / total)
            for word, count in predictions.most_common()
        ]
    def calculate_probability(self, sentence):
        words = ["<START>", "<START>"] + self.preprocess(sentence)
        probability = 1.0
        for i in range(2, len(words)):
            context = tuple(words[i-2:i])
            count = self.model[context][words[i]]
            total = self.context_counts[context]
            probability *= (
                (count + 1) /
                (total + len(self.vocabulary))
            )
        return probability
dataset = [
    "python is easy to learn",
    "python is useful for artificial intelligence",
    "machine learning uses python",
    "artificial intelligence is powerful",
    "deep learning is part of machine learning"
]
lm = AdvancedLanguageModel()
lm.train(dataset)
print("Vocabulary:", len(lm.vocabulary))
print("\nNext Word Predictions:")
print(lm.predict("python", "is"))
print("\nSentence Probability:")
print(lm.calculate_probability("python is easy"))
