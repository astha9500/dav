# --- EXPERIMENT: MULTIPLE LINEAR REGRESSION (MLR) ---
# DESCRIPTION:
# This experiment uses Scikit-Learn to perform Multiple Linear Regression. 
# It predicts a target variable using multiple input features and handles categorical 
# data encoding (Yes/No to 1/0).
#
# FORMULAS:
# 1. MLR Equation: y = b0 + b1*x1 + b2*x2 + ... + bn*xn
#    Where b0 is intercept and b1, b2... are coefficients (weights).
#
# VIVA POINTS & ANSWERS:
# - Q1: What is Multiple Linear Regression (MLR)?
#   A: MLR is an extension of SLR that uses two or more independent variables 
#      to predict a single dependent variable. It accounts for multiple factors 
#      affecting a target simultaneously.
# - Q2: What is 'Multicollinearity' and why is it bad?
#   A: It occurs when independent variables are highly correlated with each other. 
#      It's problematic because it makes it difficult for the model to determine 
#       the individual effect of each variable, leading to unstable coefficients.
# - Q3: What is R-Squared (Coefficient of Determination)?
#   A: It is a statistical measure (0 to 1) that indicates how much of the variance 
#      in the dependent variable is explained by the independent variables. 
#      1 means 100% fit, 0 means no fit.
# - Q4: Why do we check 'Adjusted R-Squared' instead of R-Squared in MLR?
#   A: Normal R-Squared always increases as you add more variables, even useless ones. 
#      Adjusted R-Squared penalizes the model for adding variables that don't improve 
#      the fit, giving a more honest evaluation.
# - Q5: How do you interpret the coefficients?
#   A: A coefficient represents the change in the dependent variable for a unit 
#      change in that specific independent variable, while keeping all other 
#      variables constant.
# - Q6: What is 'Dummy Variable Encoding'?
#   A: It's the process of converting categorical data (like "City" or "Gender") 
#      into numerical form (0s and 1s) so the regression model can process it.
# ---------------------------------------------------
#
# DIFFERENCES:
# - MLR vs SLR: MLR accounts for multiple influences on a single target.
# - MLR vs Logistic: MLR output is a continuous scale; Logistic is a probability/class.
# ---------------------------------------------------

import pandas as pd
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

df=pd.read_csv("dataset_mlr.csv")
print(df.head());print(df.info())

for col in df.select_dtypes(include="object").columns:
    df[col]=df[col].map({"Yes":1,"No":0})

X=df.iloc[:,:-1]
y=df.iloc[:,-1]

model=LinearRegression()
model.fit(X,y)
y_pred=model.predict(X)

print("Intercept:",model.intercept_)
print("Coefficients:")
for name,value in zip(X.columns,model.coef_):
    print(f"{name}: {value:.2f}")

plt.scatter(y,y_pred)
plt.plot([y.min(),y.max()],[y.min(),y.max()],color="red")
plt.xlabel("Actual");plt.ylabel("Predicted");plt.title("MLR")
plt.show()
