import sys
import nltk
import ssl
import certifi

ssl._create_default_https_context = lambda: ssl.create_default_context(cafile=certifi.where())
#print(certifi.where())

nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('webtext')
nltk.download('gutenberg')
nltk.download('genesis')
nltk.download('inaugural')
nltk.download('nps_chat')
nltk.download('treebank')
nltk.download('maxent_ne_chunker')
nltk.download('words')

from nltk.book import *

text1
tokens = text1.tokens
print(text1)
print(len(tokens))

### n grams validation
from nltk.util import ngrams

bigrams = ngrams(tokens, 2)
#print(list(bigrams)) 

from nltk import pos_tag
cnt = 0
for j in bigrams:
    first_token = j[0]
    first_tag = pos_tag([first_token])
    second_token = j[1]
    second_tag = pos_tag([second_token])
    #print(f'[First Token: {first_token}, First Tag: {first_tag}] [Second Token: {second_token}, Second Tag: {second_tag}]')
    if (first_tag[0][1][0] == 'J') and (second_tag[0][1][0] == 'N'):
        cnt += 1
        print(first_token + " " + second_token )
    if cnt == 10:
        break

trigrams = ngrams(tokens, 3)
cnt = 0
print(type(trigrams))
sample_cnt = 0
for j in trigrams:
    if sample_cnt < 2:
        print(f'Sample trigram before condition: {j}')
        print(f'Trigram datatype before POS tagging: {type(j)}')
        sample_pos_tags = pos_tag(list(j))
        print(f'Sample POS tags: {sample_pos_tags}')
        print(f'POS-tagged datatype: {type(sample_pos_tags)}')
        sample_cnt += 1
    if (pos_tag([j[0]])[0][1][0] == 'D') and (pos_tag([j[1]])[0][1][0] == 'J') and ((pos_tag([j[2]])[0][1][0] == 'N')):
        print(j)
        cnt += 1
    if cnt == 100:
        break

from nltk.collocations import BigramCollocationFinder
from nltk.collocations import *
import matplotlib.pyplot as plt
finder = BigramCollocationFinder.from_words(tokens)

for k, v in  list(finder.ngram_fd.items())[:10]:
    print(k,v)


from nltk import FreqDist
test = FreqDist(text1.tokens).most_common(10)
print(test)

#fdist = FreqDist(text1.tokens)
#test = fdist.most_common(10)
#print(test)
#fdist.plot(10)
#plt.show()

#FreqDist.plot(FreqDist(text1.tokens), 10)
#plt.show()

from nltk.corpus import stopwords
sw_list = stopwords.words('english')

sw_list.extend([',','=','/','.',';','"','-','!',"'",'?','|','_','--',':','#','$','''"''','..'])
tokens_after_sw = []
for each in text1.tokens:
    if each.lower() not in sw_list:
        tokens_after_sw.append(each)

FreqDist(tokens_after_sw).plot(10)


from urllib import request
url = "http://www.gutenberg.org/files/2554/2554-0.txt"
response = request.urlopen(url)
raw = response.read().decode('utf8')
print(type(raw))
print(len(raw))
print(raw[:75])

from wordcloud import WordCloud
from matplotlib import pyplot as plt

wordcloud = WordCloud(width=800, height=400, max_words=100, background_color='white').generate(raw)

sample = FreqDist(raw).most_common(10)
print(sample)
plt.figure(figsize=(10,5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
#plt.show()

#### NER Named Entity recoignition

from nltk import word_tokenize, ne_chunk
from matplotlib import pyplot as plt

from nltk.draw.tree import draw_trees
nltk.download('maxent_ne_chunker_tab')
test = "Akash works at Amazon at Seattle, Texas"

tokens = word_tokenize(test)
tags = pos_tag(tokens)

entities = ne_chunk(tags, binary=True)
print(entities)

for j in str(entities).split('\n'):
    if len(j.split('NE')) == 2:
        print(j.split('NE')[1].split('/')[0].lstrip())


##### Text representation #####
import pandas as pd
import numpy as np

df = pd.read_csv("IMDB-Movie-Data.csv")
df .head()

