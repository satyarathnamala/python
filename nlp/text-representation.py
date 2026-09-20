
import pandas as pd
import numpy as np

df = pd.read_csv("IMDB-Movie-Data.csv")
print(df.head())

print(df.shape)
print(df.loc[0, 'Genre'])
print(df.loc[0:5, 'Genre'].str.split(','))

data = df['Genre'].str.split(',')
print(data)

from mlxtend.preprocessing import TransactionEncoder
te = TransactionEncoder()
print(te.fit(data).transform(data))
print(te.fit(data).transform(data).astype(int))

print(te.columns_)

tr_data = pd.DataFrame(te.fit(data).transform(data).astype('int'), columns= te.columns_)
print(tr_data)

### term freequence ###

from sklearn.feature_extraction.text import CountVectorizer
print(df.loc[:5 , 'Genre'].head())
print(df.loc[:5, 'Description'].head())

cv = CountVectorizer()
print(f"fit : {cv.fit(df.loc[:5, 'Description'].values)}")
print(f" Data : {cv.transform(df.loc[:5, 'Description'].values)}")

print(cv.transform(df['Description'].values).todense())

print(cv.vocabulary_)
print(sorted(cv.vocabulary_))

str_df = pd.DataFrame(cv.transform(df['Description'].values).todense(), columns= sorted(cv.vocabulary_))
print(str_df)

### using TF - IDF 

from sklearn.feature_extraction.text import TfidfVectorizer
fidf = TfidfVectorizer()
print(fidf.fit(df.loc[:5, 'Description'].values))
print(fidf.transform(df.loc[:5,'Description'].values).todense())

tfidf_df = pd.DataFrame(fidf.transform(df['Description'].values).todense(), columns = sorted(fidf.vocabulary_))
print(tfidf_df)