<<<<<<< HEAD
import ssl
import nltk

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context


nltk.download('punkt_tab')
nltk.download('averaged_perceptron_tagger_eng')

sentence = 'The cat is sleeping on the mat'

tokens = nltk.word_tokenize(sentence)

=======
import nltk
nltk.download('averaged_perceptron_tagger_eng')
sentence = "The cat is sleeping on the mat"
tokens = nltk.word_tokenize(sentence)
>>>>>>> 46d98b8ee99f1015622b2a78f4ef0c094df875a1
pos_tags = nltk.pos_tag(tokens)

print(pos_tags)