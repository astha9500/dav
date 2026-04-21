# --- EXPERIMENT: SIMPLE LINEAR REGRESSION (SLR) ---
# DESCRIPTION:
# This experiment implements Simple Linear Regression from scratch to predict a 
# dependent variable (Salary) based on an independent variable (Years of Experience).
#
# FORMULAS:
# 1. Regression Equation: y = mx + b
# 2. Slope (m): m = sum((x - x_mean) * (y - y_mean)) / sum((x - x_mean)^2)
# 3. Intercept (b): b = y_mean - m * x_mean
# 4. Mean: sum(x) / n
#
# VIVA POINTS & ANSWERS:
# - Q1: What is Simple Linear Regression (SLR)?
#   A: It is a statistical method used to model the relationship between a single 
#      independent variable (predictor) and a single dependent variable (target). 
#      The goal is to find a linear equation that best fits the data points.
# - Q2: What is the 'Ordinary Least Squares' (OLS) principle?
#   A: OLS is the method used to estimate the coefficients (m and b). It works 
#      by minimizing the 'Sum of Squared Residuals', which is the total squared 
#      vertical distance between the actual data points and the regression line.
# - Q3: What is a 'Residual' or 'Error term'?
#   A: A residual is the difference between an observed value and the value 
#      predicted by the model (y - y_pred). If a point is on the line, residual is 0.
# - Q4: How do you interpret the Slope (m) and Intercept (b)?
#   A: The Slope (m) represents the change in Y for every 1-unit increase in X. 
#      The Intercept (b) is the value of Y when X is zero (the starting point).
# - Q5: What are the assumptions of Linear Regression?
#   A: 1. Linearity (Relationship is a straight line), 2. Independence of errors, 
#      3. Homoscedasticity (constant variance of errors), 4. Normality of error distribution.
# - Q6: What is the difference between SLR and Correlation?
#   A: Correlation quantified the strength and direction of a relationship (ranges -1 to 1). 
#      Regression is used for prediction and defines the exact functional form (equation).
# --------------------------------------------------
#
# DIFFERENCES:
# - SLR vs MLR: SLR has 1 predictor (x); MLR has 2 or more predictors (x1, x2...).
# - SLR vs Logistic: SLR predicts continuous numbers; Logistic predicts categories (0 or 1).
# --------------------------------------------------
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

df=pd.read_csv("dataset_slr.csv")
x=df["YearsExperience"].to_numpy(dtype=float)
y=df["Salary"].to_numpy(dtype=float)

x_mean=np.mean(x);y_mean=np.mean(y)
numerator=np.sum((x-x_mean)*(y-y_mean))
denominator=np.sum((x-x_mean)**2)

if denominator==0:raise ValueError("Cannot fit regression")

m=numerator/denominator
b=y_mean-m*x_mean
y_pred=m*x+b

plt.scatter(x,y)
sorted_idx=np.argsort(x)
plt.plot(x[sorted_idx],y_pred[sorted_idx],color="red")
plt.xlabel("YearsExperience");plt.ylabel("Salary");plt.title("SLR")
plt.show()

print(f"y = {m:.2f}x + {b:.2f}")