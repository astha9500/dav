# --- EXPERIMENT: TEXT ANALYSIS (SENTIMENT, SPAM, WORDCLOUD) ---
# DESCRIPTION:
# This experiment performs three core NLP tasks:
# 1. Sentiment Analysis: Determining if text is positive/negative.
# 2. Spam Detection: Building a Naive Bayes classifier.
# 3. Word Cloud: Visualizing word frequency in a cloud format.
#
# KEY FORMULAS/THEORIES:
# 1. Polarity: Range [-1, 1]. -1 is negative, 1 is positive.
# 2. Bayes' Theorem (for Spam): P(A|B) = [P(B|A) * P(A)] / P(B).
#    Predicts 'Spam' given 'Words' in the message.
#
# VIVA POINTS & ANSWERS:
# - Q1: What is 'Sentiment Polarity'?
#   A: It is a float value within [-1, 1] where -1 means strong negative 
#      emotion, 0 means neutral, and 1 means strong positive emotion.
# - Q2: How does a Naive Bayes classifier work for text?
#   A: It uses probability. It calculates P(Category|Word), assuming that 
#      each word contributes independently to the probability of the category 
#      (this is the "Naive" assumption).
# - Q3: What is 'Stop-word removal'?
#   A: It is the process of removing common words like "the", "a", "is" 
#      which don't add meaningful value to the spam/sentiment prediction but 
#      increase data noise.
# - Q4: What is 'Tokenization'?
#   A: The process of splitting a raw string of text into a list of words 
#      or chunks (tokens) for processing.
# - Q5: What is a Word Cloud?
#   A: A visualization where the font size of a word is proportional to its 
#      frequency in the dataset. It helps identify dominant themes/topics quickly.
# - Q6: What is a Document-Term Matrix (DTM)?
#   A: A mathematical matrix that describes the frequency of terms that 
#      occur in a collection of documents. (Output of CountVectorizer).
# ---------------------------------------------------
#
# ---------------------------------------------------

#--sentiment--
import pandas as pd
from textblob import TextBlob

df = pd.read_csv("data.csv")
df = df.dropna(subset=["text"])

df["sentiment"] = df["text"].apply(lambda x: TextBlob(str(x)).sentiment.polarity)

print(df[["text","sentiment"]])

#--spam--
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split

df = pd.read_csv("data.csv")

X = df["text"]
y = df["label"]

cv = CountVectorizer()
X = cv.fit_transform(X)

X_train,X_test,y_train,y_test = train_test_split(X,y,test_size=0.2)

model = MultinomialNB()
model.fit(X_train,y_train)

y_pred = model.predict(X_test)

print(y_pred)

#--word cloud--
import pandas as pd
from wordcloud import WordCloud
import matplotlib.pyplot as plt

df = pd.read_csv("data.csv")
text = " ".join(str(i) for i in df["text"].dropna())
wc = WordCloud(width=800,height=400,background_color="white").generate(text)

plt.imshow(wc,interpolation="bilinear")
plt.axis("off")
plt.title("Word Cloud")
plt.show()
