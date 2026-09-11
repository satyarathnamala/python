<<<<<<< HEAD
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
=======
import warnings
warnings.filterwarnings("ignore")
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('averaged_perceptoron_trigger')
nltk.download('tagsets')

import pandas as pd
import numpy as np
import csv

df = pd.read_csv('Tweets.csv')
df.head(2)
print(df.head(2))

print(np.random.choice(df['text'], 5))

print(df.loc[:5, 'text'].str.split(' '))

print(df.loc[:5, 'text'].str.lower().str.split(' '))

print(df.loc[:5, 'text'].str.replace('@', '').str.lower().str.split(' '))

for each in df.loc[:5, 'text'].str.lower():
    print(nltk.word_tokenize(each))

from nltk.corpus import stopwords
sw_list = set(stopwords.words('english'))
#print(sw_list) 

sw_list.update(['@',"'",".","/","!","'ve","n't","$","'s"])

#print(sw_list)
tokenized_data=[]
for each in df.loc[:2, "text"].str.lower():
    tokenized_data.append(nltk.word_tokenize(each))
print(tokenized_data)

print("====================")

data = []
for line in tokenized_data:
    processed_lines = []
    for word in line:
        if word not in sw_list:
            processed_lines.append(word)
    data.append(processed_lines)
print(data)

#### Sentence tokenization

print("====================")

df.loc[5, "text"].lower().split('.')

sentense_tokenize = nltk.sent_tokenize(df.loc[5, "text"].lower())
print(sentense_tokenize)

### stemming 

from nltk.stem import PorterStemmer
p_stemmer = PorterStemmer()

print(p_stemmer.stem('help'))
print(p_stemmer.stem('helped'))
print(p_stemmer.stem('helping'))

from nltk.stem import SnowballStemmer
s_steammer = SnowballStemmer('english')
print(s_steammer.stem('help'))
print(s_steammer.stem('helped'))
print(s_steammer.stem('helping'))


### word tokenization
from nltk import word_tokenize

string_for_stemming = df.loc[:100, "text"].str.lower()

words_in_each_string = []
for each_string in string_for_stemming:
    words_in_each_string.append(word_tokenize(each_string))
print(words_in_each_string)

original_words_list = []
p_stemmed_list = []
s_stemmed_list = []

for each_list in words_in_each_string:
    print(each_list)
    print("=======")
    for word in each_list:
        original_words_list.append(word)
        p_stemmed_list.append(p_stemmer.stem(word))
        s_stemmed_list.append(s_steammer.stem(word))

data = pd.DataFrame(original_words_list, columns=["Original Word"])
data['Porter_Steming'] = p_stemmed_list
data["Snowball_stemming"] = s_stemmed_list

print(data)

data.drop_duplicates(inplace = True)
print(data)

### Lemmatization

nltk.download('wordnet')
from nltk.stem import WordNetLemmatizer
lemmatized = WordNetLemmatizer()
print(lemmatized.lemmatize('amazed'))
print(lemmatized.lemmatize('amazed', pos = 'v'))

### Tagging parts of Speech(PoS)

import nltk
text = df.loc[5, 'text']
print(text)

tokens_list = nltk.word_tokenize(text)
print(tokens_list)

token_after_sw = []
for word in tokens_list:
    if word not in sw_list:
        token_after_sw.append(word)
tagged_tokens = nltk.pos_tag(token_after_sw)
print(tagged_tokens)

nltk.download('tagsets_json')
test = nltk.help.upenn_tagset()
print(test)

### get only verb, adjectivew etc etc
def get_poc(tag):
    if tag.startswith("J"):
        return 'a'
    elif tag.startswith("V"):
        return 'v'
    elif tag.startswith("N"):
        return 'n'
    elif tag.startswith('R'):
        return 'r'
    else:
        return 'n'

for token, tag in tagged_tokens:
    print("Word:", token, "\n Lemmatized Word: ",  lemmatized.lemmatize(token.lower(), pos =  get_poc(tag)))
    print("************************")

>>>>>>> 46d98b8ee99f1015622b2a78f4ef0c094df875a1
