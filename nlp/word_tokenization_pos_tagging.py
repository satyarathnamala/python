import nltk
nltk.download('averaged_perceptron_tagger_eng')
sentence = "The cat is sleeping on the mat"
tokens = nltk.word_tokenize(sentence)
pos_tags = nltk.pos_tag(tokens)

print(pos_tags)