import ssl
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context


nltk.download("wordnet")

stemmer = PorterStemmer()
lemmatizer = WordNetLemmatizer()

text = "The runners were running in the race while others watched the running event"
words = text.lower().split()

unique_stem = set()
for word in words:
    unique_stem.add(stemmer.stem(word))

unique_lemme = set()
for word in words:
    unique_lemme.add(lemmatizer.lemmatize(word, pos='v'))

print("Original text words")
print((list(set(words))))

print("Final stemmed words")
print(sorted(list(unique_stem)))

print("Final lemma words")
print(sorted(list(unique_lemme)))