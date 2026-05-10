import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')

sentence = "Natural language processing is amazing and very useful"


words = word_tokenize(sentence)


stop_words = set(stopwords.words('english'))


filtered_words = [word for word in words if word.lower() not in stop_words]

print("Original:", words)
print("Filtered:", filtered_words)