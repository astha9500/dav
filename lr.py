# --- EXPERIMENT: LOGISTIC REGRESSION ---
# DESCRIPTION:
# Despite the name 'lr.py', this is a Classification experiment. It uses 
# Logistic Regression to classify data into discrete categories (like 0/1).
# It uses train-test splitting and evaluates accuracy via a confusion matrix.
#
# FORMULAS:
# 1. Sigmoid Function: f(z) = 1 / (1 + e^-z) 
#    Maps any real-valued number into a value between 0 and 1.
# 2. Logit Link: log(p / (1-p)) = b0 + b1*x
#
# VIVA POINTS & ANSWERS:
# - Q1: Is Logistic Regression for Regression or Classification?
#   A: It is strictly for CLASSIFICATION. The name "regression" is historical 
#      because it uses a linear combination of inputs, but it predicts discrete 
#      categories (like Spam/Not Spam).
# - Q2: How does the Sigmoid Function work?
#   A: The sigmoid function takes any real value and squashes it into a range 
#      between 0 and 1. This output is interpreted as the probability of 
#      belonging to the positive class.
# - Q3: What is the 'Decision Boundary'?
#   A: It is the threshold used to convert probabilities into classes. Usually, 
#      it is 0.5; if prob >= 0.5, class 1; if prob < 0.5, class 0.
# - Q4: What is a 'Confusion Matrix'?
#   A: A performance measurement table with four values: True Positive (TP), 
#      True Negative (TN), False Positive (FP), and False Negative (FN). 
#      It helps visualize where the model is making mistakes.
# - Q5: What is 'Precision' vs 'Recall'?
#   A: Precision is the accuracy of positive predictions (TP / (TP+FP)). 
#      Recall is the ability to find all positive instances (TP / (TP+FN)).
# - Q6: Why not use Linear Regression for Classification?
#   A: 1. Linear regression output can go above 1 or below 0. 
#      2. It assumes a linear change, whereas classification often has a 
#         sharper transition between classes.
# ---------------------------------------------------
#
# DIFFERENCES:
# - Logistic vs Linear: Linear predicts numbers (price/height); Logistic 
#   predicts classes (success/failure).
# ---------------------------------------------------
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

df = pd.read_csv("data.csv")
X = df[["col1", "col2", "col3"]]
y = df["target"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = LogisticRegression()
model.fit(X_train, y_train)
y_pred = model.predict(X_test)

print(accuracy_score(y_test, y_pred))
print(confusion_matrix(y_test, y_pred))
print(classification_report(y_test, y_pred))