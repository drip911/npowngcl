import nltk
import string
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from collections import Counter

text = "Natural language processing is amazing and language processing is fun and useful."

words = word_tokenize(text.lower())

words = [w for w in words if w not in string.punctuation]

stop_words = set(stopwords.words('english'))
filtered_words = [w for w in words if w not in stop_words]


freq = Counter(filtered_words)

print("Word Frequencies:")
for word, count in freq.most_common():
    print(word, ":", count)