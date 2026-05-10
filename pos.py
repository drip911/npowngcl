import nltk
from nltk.tokenize import word_tokenize
from nltk import pos_tag
from collections import Counter


with open("input.txt", "r") as file:
    text = file.read()


words = word_tokenize(text)


pos_tags = pos_tag(words)


nouns = [word for word, tag in pos_tags if tag.startswith('NN')]

pos_freq = Counter(tag for word, tag in pos_tags)


print("POS Tags:\n", pos_tags)
print("\nNouns:\n", nouns)
print("\nPOS Frequency:\n", dict(pos_freq))