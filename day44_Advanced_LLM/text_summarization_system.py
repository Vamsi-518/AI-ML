import re
from collections import Counter
class TextSummarizer:
    def __init__(self):
        self.stop_words = {
            "is", "the", "a", "an", "and", "or",
            "in", "of", "to", "for", "are", "was",
            "with", "on", "this", "that", "it"
        }
    def preprocess(self, text):
        words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
        return [
            word for word in words
            if word not in self.stop_words
        ]
    def split_sentences(self, text):
        sentences = re.split(r'(?<=[.!?])\s+', text.strip())
        return [s.strip() for s in sentences if s.strip()]
    def calculate_frequency(self, text):
        words = self.preprocess(text)
        return Counter(words)
    def score_sentences(self, sentences, frequency):
        scores = {}
        for sentence in sentences:
            words = self.preprocess(sentence)
            if not words:
                scores[sentence] = 0
                continue
            score = sum(
                frequency[word] for word in words
            ) / len(words)
            scores[sentence] = score
        return scores
    def summarize(self, text, summary_count=3):
        sentences = self.split_sentences(text)
        if not sentences:
            return "No text available."
        frequency = self.calculate_frequency(text)
        scores = self.score_sentences(
            sentences, frequency
        )
        ranked = sorted(
            enumerate(sentences),
            key=lambda item: scores[item[1]],
            reverse=True
        )
        selected = sorted(
            ranked[:summary_count],
            key=lambda item: item[0]
        )
        return " ".join(
            sentence for _, sentence in selected
        )
text = """
Artificial intelligence is transforming modern technology.
Machine learning is an important part of artificial intelligence.
Python is widely used for machine learning development.
Deep learning uses neural networks to solve complex problems.
Natural language processing helps computers understand human language.
AI applications are used in healthcare, education and business.
"""
summarizer = TextSummarizer()
result = summarizer.summarize(text, 3)
print("ORIGINAL TEXT:")
print(text)
print("\nGENERATED SUMMARY:")
print(result)
