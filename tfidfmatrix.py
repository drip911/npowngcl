from sklearn.feature_extraction.text import TfidfVectorizer


documents = [
    "natural language processing is amazing",
    "language processing and machine learning",
    "deep learning is part of artificial intelligence"
]

vectorizer = TfidfVectorizer(stop_words='english')

tfidf_matrix = vectorizer.fit_transform(documents)

features = vectorizer.get_feature_names_out()

matrix = tfidf_matrix.toarray()

print("Features:\n", features)
print("\nTF-IDF Matrix:\n", matrix)