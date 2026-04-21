# --- EXPERIMENT: COMPREHENSIVE DATA ANALYSIS & STATS ---
# DESCRIPTION:
# This is a master script showing Data Manipulation (Pandas), Statistical 
# Testing (Scipy), and Model Fitting (Statsmodels/Sklearn).
#
# STATISTICAL TESTS:
# 1. T-test: Compares the means of two groups.
# 2. Pearson Correlation: Measures linear relationship (-1 to 1).
# 3. Shapiro-Wilk Test: Checks if data follows a Normal Distribution.
#
# VIVA POINTS & ANSWERS:
# - Q1: What is a P-Value and why is 0.05 the magic number?
#   A: A p-value is the probability that your results occurred by random 
#      chance. 0.05 (5%) is the standard significance level; if p < 0.05, we 
#      reject the Null Hypothesis and say the result is 'Statistically Significant'.
# - Q2: When do we use a T-test instead of Z-test?
#   A: We use a T-test when the sample size is small (<30) or the population 
#      standard deviation is unknown.
# - Q3: What is 'Correlation' vs 'Causation'?
#   A: Correlation means two things move together (like ice cream sales and 
#      shark attacks). Causation means one thing *causes* the other. 
#      Correlation does NOT imply causation.
# - Q4: Why do we 'Step Down' to describe data (df.describe)?
#   A: To get a bird's eye view. It tells us about the central tendency (Mean/Median) 
#      and the spread (Std Dev/Quartiles) of the dataset.
# - Q5: What is 'Feature Scaling' and why is it needed?
#   A: It brings all variables (like Age 20-80 and Salary 20k-80k) to the 
#      same scale. This prevents variables with larger ranges from dominating 
#      the distance calculations in models.
# - Q6: What is a 'Null Hypothesis' (H0)?
#   A: It is the assumption that there is NO effect or difference. Stats 
#      tests check if we have enough evidence to prove it wrong.
# ---------------------------------------------------
#
# ---------------------------------------------------

import pandas as pd
import numpy as np
import scipy.stats as stats
import statsmodels.api as sm
from sklearn.preprocessing import StandardScaler

# -----------------------------
# 1. LOAD DATA
# -----------------------------
try:
    df = pd.read_csv("data.csv")
    print("Dataset Loaded")
except:
    print("Using Sample Data")
    df = pd.DataFrame({
        'a': range(10),
        'b': range(10, 20)
    })

# -----------------------------
# 2. BASIC INFO
# -----------------------------
print(df.head())
df.info()
print(df.describe())
print(df.isnull().sum())

# -----------------------------
# 3. SELECT NUMERIC COLUMNS
# -----------------------------
numeric_cols = df.select_dtypes(include=np.number).columns

if len(numeric_cols) >= 2:
    col1 = numeric_cols[0]
    col2 = numeric_cols[1]
else:
    raise Exception("Not enough numeric columns")

# -----------------------------
# 4. GROUPING (if possible)
# -----------------------------
print(df.groupby(col1).mean())

# -----------------------------
# 5. NUMPY OPERATIONS
# -----------------------------
arr = np.array(df[col2])

print(arr)
print("Mean:", np.mean(arr))
print("Median:", np.median(arr))
print("Std Dev:", np.std(arr))
print("Linspace:", np.linspace(0, 10, 5))

# -----------------------------
# 6. STATISTICAL TESTS
# -----------------------------
x_data = np.random.randn(100)
y_data = np.random.randn(100)

print("T-test:", stats.ttest_ind(x_data, y_data))
print("Correlation:", stats.pearsonr(x_data, y_data))
print("Normality:", stats.shapiro(x_data))
print("PDF:", stats.norm.pdf(0))
print("Describe:", stats.describe(x_data))

# -----------------------------
# 7. REGRESSION
# -----------------------------
X = sm.add_constant(x_data)
model = sm.OLS(y_data, X)
results = model.fit()

print(results.summary())
print(results.predict(X))

# -----------------------------
# 8. SCALING
# -----------------------------
scaler = StandardScaler()
X_clean = x_data.reshape(-1, 1)

scaled = scaler.fit_transform(X_clean)
inv = scaler.inverse_transform(scaled)

print("Scaler Params:", scaler.get_params())

# -----------------------------
print("Execution Completed")