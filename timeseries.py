# --- EXPERIMENT: TIME SERIES ANALYSIS (SMOOTHING & TREND) ---
# DESCRIPTION:
# This experiment breaks down time series data using rolling means (trend) 
# and exponential smoothing to understand patterns and filter out noise.
#
# KEY CONCEPTS:
# 1. Rolling Mean (Moving Average): Calculates average of 'N' previous points.
# 2. Exponential Moving Average (EWM): Gives more weight to recent data points.
# 3. Lagging: Shifting data in time (e.g., to create a 'naive' forecast).
#
# VIVA POINTS & ANSWERS:
# - Q1: What are the main components of a Time Series?
#   A: 1. Trend (Upward or downward long-term movement), 2. Seasonality (Fluctuations 
#      that repeat periodically), 3. Cyclicity (Pattern with no fixed period), 
#      4. Residual/Noise (Random variations).
# - Q2: What is a 'Moving Average' and its purpose?
#   A: It is a technique to smooth data by averaging points within a "window". 
#      It helps in reducing short-term fluctuations and highlighting long-term trends.
# - Q3: Difference between Simple Moving Average (SMA) and Exponential Smoothing (EWM)?
#   A: SMA gives equal weight to all points in the window. EWM gives more weight 
#      to recent data points, making it more responsive to new changes in data.
# - Q4: What is 'Lagging' in data preprocessing?
#   A: Shifting the series by 'k' time steps. It is often used to see if a past 
#      event correlates with a future event (input for forecasting).
# - Q5: How do you handle missing values in time series?
#   A: You cannot just drop them as it breaks the timeline. You use 
#      Interpolation, Forward Fill (use previous value), or Backward Fill.
# ---------------------------------------------------
#
# ---------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

# Convert date column
df["date"] = pd.to_datetime(df["date"])
df.set_index("date", inplace=True)

# Replace 'value' with actual column name
series = df["value"]

# Trend (rolling mean)
df["trend"] = series.rolling(window=5).mean()

# Exponential smoothing
df["smooth"] = series.ewm(span=5).mean()

# Forecast (lag)
df["forecast"] = series.shift(1)

# Plot
plt.figure(figsize=(10,5))
plt.plot(series, label="Original")
plt.plot(df["trend"], label="Trend")
plt.plot(df["smooth"], label="Smoothed")
plt.title("Time Series Analysis")
plt.legend()
plt.grid()
plt.show()