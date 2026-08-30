#### this tokenization is to remove the stop words and count the words for tokenization

import nltk
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
nltk.download('punkt_tab')
nltk.download('stopwords')

#text="This is a sample text for tokenization and stop and removal."
text = f"The rapid growth of artificial intelligence has completely transformed modern technology. Machine learning models are now capable of processing massive amounts of data in seconds. Although these complex algorithms might seem intimidating at first, understanding the foundational concepts of text preprocessing—such as tokenization and stop word removal—makes the entire system much easier to comprehend!"


print(len(text.split()))
tokens = word_tokenize(text)

stop_words=set(stopwords.words("english"))
filtered_tokens = [token for token in tokens if token not in stop_words]

print(filtered_tokens)
print(len(filtered_tokens))

#### output : ['This', 'sample', 'text', 'tokenization', 'stop', 'removal', '.']
## output removed is, a for in the above sentence
### Ideally it removed all the Articles (a, an , the), prepositions(in, on, at), Conjuctions ("and","but","or") and pronuns ("He", "His, "Her)