# ==========================================
# Tokenization Demo using NLTK
# ==========================================

import nltk
from nltk.tokenize import word_tokenize, sent_tokenize

# Download tokenizer data (only first time)
nltk.download("punkt")

text = """
Artificial Intelligence is transforming the world.
Natural Language Processing is a branch of AI.
ChatGPT is an example of an NLP application.
Tokenization is the first step in NLP.
"""

print("=" * 50)
print("Original Text")
print("=" * 50)
print(text)

# -----------------------------
# Sentence Tokenization
# -----------------------------
print("\n" + "=" * 50)
print("Sentence Tokenization")
print("=" * 50)

sentences = sent_tokenize(text)

for i, sentence in enumerate(sentences, start=1):
    print(f"Sentence {i}: {sentence}")

# -----------------------------
# Word Tokenization
# -----------------------------
print("\n" + "=" * 50)
print("Word Tokenization")
print("=" * 50)

words = word_tokenize(text)

for i, word in enumerate(words, start=1):
    print(f"{i}. {word}")

# -----------------------------
# Statistics
# -----------------------------
print("\n" + "=" * 50)
print("Statistics")
print("=" * 50)

print("Total Sentences :", len(sentences))
print("Total Words     :", len(words))

print("\nProgram Executed Successfully!")