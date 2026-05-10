import nltk
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, WordNetLemmatizer


nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
nltk.download('wordnet')

text = "Natural language processing is amazing! It helps computers understand human language."


tokens = word_tokenize(text)


tokens = [word.lower() for word in tokens]


tokens = [word for word in tokens if word not in string.punctuation]


stop_words = set(stopwords.words('english'))
tokens = [word for word in tokens if word not in stop_words]


stemmer = PorterStemmer()
stemmed_words = [stemmer.stem(word) for word in tokens]


lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in tokens]


print("Original Text:\n", text)
print("\nTokens:", tokens)
print("\nStemmed Words:", stemmed_words)
print("\nLemmatized Words:", lemmatized_words)