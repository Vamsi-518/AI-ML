
import random
from collections import defaultdict, Counter
class TextGenerationEngine:
    def __init__(self, temperature=1.0):
        self.model = defaultdict(Counter)
        self.temperature = temperature
    def train(self, text):
        words = text.lower().split()
        for i in range(len(words) - 2):
            context = tuple(words[i:i+2])
            next_word = words[i+2]
            self.model[context][next_word] += 1
    def predict_next(self, context):
        predictions = self.model.get(tuple(context), Counter())
        if not predictions:
            return None
        words = list(predictions.keys())
        scores = list(predictions.values())
        adjusted = [
            score ** (1 / self.temperature)
            for score in scores
        ]
        return random.choices(
            words,
            weights=adjusted,
            k=1
        )[0]
    def generate(self, prompt, max_words=20):
        result = prompt.lower().split()
        for _ in range(max_words):
            if len(result) < 2:
                break
            next_word = self.predict_next(result[-2:])
            if next_word is None:
                break
            result.append(next_word)
        return " ".join(result)
text = """
python is a programming language
python is useful for machine learning
machine learning is part of artificial intelligence
artificial intelligence uses data
python is popular for artificial intelligence
"""
engine = TextGenerationEngine(temperature=1.0)
engine.train(text)
print(engine.generate("python is", 15))
