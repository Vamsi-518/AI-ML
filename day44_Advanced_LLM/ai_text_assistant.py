import re
from collections import Counter
class AITextAssistant:
    def __init__(self):
        self.stop_words = {
            "is", "the", "a", "an", "and", "or",
            "to", "of", "in", "for", "with", "on"
        }
        self.replacements = {
            "dont": "don't",
            "cant": "can't",
            "wont": "won't",
            "teh": "the",
            "langauge": "language"
        }
    def clean_text(self, text):
        text = re.sub(r"\s+", " ", text)
        return text.strip()
    def correct_text(self, text):
        words = text.split()
        corrected = []
        for word in words:
            punctuation = ""
            clean_word = word.lower().strip(".,!?")
            if word.endswith((".", ",", "!", "?")):
                punctuation = word[-1]
            replacement = self.replacements.get(
                clean_word, clean_word
            )
            if word.istitle():
                replacement = replacement.capitalize()
            corrected.append(replacement + punctuation)
        return " ".join(corrected)
    def extract_keywords(self, text, limit=5):
        words = re.findall(r"\b\w+\b", text.lower())
        filtered = [
            word for word in words
            if word not in self.stop_words
        ]
        frequency = Counter(filtered)
        return frequency.most_common(limit)
    def summarize(self, text, count=2):
        sentences = re.split(r'(?<=[.!?])\s+', text)
        sentences = [s.strip() for s in sentences if s.strip()]
        if len(sentences) <= count:
            return text
        frequency = Counter(
            word for word in re.findall(r"\b\w+\b", text.lower())
            if word not in self.stop_words
        )
        scored = []
        for index, sentence in enumerate(sentences):
            words = re.findall(r"\b\w+\b", sentence.lower())
            score = sum(frequency[word] for word in words)
            scored.append((score, index, sentence))
        best = sorted(
            scored,
            reverse=True
        )[:count]
        best.sort(key=lambda item: item[1])
        return " ".join(item[2] for item in best)
    def analyze(self, text):
        print("\nTEXT ANALYSIS")
        print("-" * 40)
        print("Characters:", len(text))
        print("Words:", len(text.split()))
        print("Keywords:", self.extract_keywords(text))
        print("\nCorrected Text:")
        print(self.correct_text(text))
        print("\nSummary:")
        print(self.summarize(text))
assistant = AITextAssistant()
text = """
Python is a powerful programming langauge.
Machine learning helps computers learn from data.
Artificial intelligence is transforming the world.
Python is widely used for AI development.
"""
assistant.analyze(text)
