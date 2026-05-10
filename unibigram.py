from collections import Counter
import math


corpus = "natural language processing is fun and language processing is useful"

tokens = corpus.split()


unigram_counts = Counter(tokens)
total_words = len(tokens)
vocab_size = len(unigram_counts)

def unigram_prob(word):
    return (unigram_counts[word] + 1) / (total_words + vocab_size)


bigrams = [(tokens[i], tokens[i+1]) for i in range(len(tokens)-1)]
bigram_counts = Counter(bigrams)

def bigram_prob(w1, w2):
    return (bigram_counts[(w1, w2)] + 1) / (unigram_counts[w1] + vocab_size)

def sentence_prob(sentence):
    words = sentence.split()
    
    prob = 1
    
    
    prob *= unigram_prob(words[0])
    
    
    for i in range(len(words)-1):
        prob *= bigram_prob(words[i], words[i+1])
    
    return prob


print("Unigram Prob(language):", unigram_prob("language"))
print("Bigram Prob(language → processing):", bigram_prob("language", "processing"))

sentence = "language processing is fun"
print("Sentence Probability:", sentence_prob(sentence))