import re

text = "Hello!!! Python @ AI # Machine Learning."
text = text.lower()
text = re.sub(r"[^a-z0-9\s]", "", text)
print("Clean Text:", text)