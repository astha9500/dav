# --- EXPERIMENT: ARIMA TIME SERIES FORECASTING ---
# DESCRIPTION:
# ARIMA stands for Auto-Regressive Integrated Moving Average. This experiment 
# models time-series data to forecast future values based on past trends.
#
# FORMULAS/PARAMETERS (p, d, q):
# 1. p (AR - AutoRegressive): Uses the relationship between an observation 
#    and a number of lagged observations.
# 2. d (I - Integrated): Uses differencing of raw observations to make 
#    the time series stationary.
# 3. q (MA - Moving Average): Uses the dependency between an observation 
#    and a residual error from a moving average model.
#
# VIVA POINTS & ANSWERS:
# - Q1: What does ARIMA stand for?
#   A: Auto-Regressive Integrated Moving Average. It handles the linear trends 
#      and noise in time-series data.
# - Q2: What is 'Stationarity' and why is it essential?
#   A: Data is stationary if its mean, variance, and autocorrelation do not change 
#      over time. ARIMA requires stationarity to ensure that the patterns extracted 
#      from past data will remain valid for the future.
# - Q3: What is 'Differencing' (The 'I' in ARIMA)?
#   A: It is the process of subtracting a previous value from the current value 
#      to remove trends and seasonality, helping make the series stationary.
# - Q4: How do you choose the p, d, q parameters?
#   A: p (AR) is chosen using PACF plots; q (MA) is chosen using ACF plots; 
#      d (I) is the number of times you differenced the data to make it stationary.
# - Q5: What is 'White Noise' in time series?
#   A: It is purely random data with a mean of zero and constant variance. 
#      A good model should have residuals that look like white noise.
# - Q6: What is a 'Lag'?
#   A: A lag is a fixed time interval. For example, if you predict today's price 
#      based on yesterday's, that is a lag of 1.
# ---------------------------------------------------
#
# DIFFERENCES:
# - ARIMA vs Simple Smoothing: ARIMA is more complex and handles trends 
#   and errors separately; Smoothing just averages out noise.
# ---------------------------------------------------
import pandas as pd
from statsmodels.tsa.arima.model import ARIMA
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data.csv")

# Convert 'date' column to datetime and set as index (time series requirement)
df["date"] = pd.to_datetime(df["date"])
df.set_index("date", inplace=True)

# Build ARIMA model with parameters (p=1, d=1, q=1)
model = ARIMA(df["value"], order=(1,1,1))

# Fit the model on data
model_fit = model.fit()

# Forecast next 5 future values
forecast = model_fit.forecast(steps=5)

# Plot original data and forecasted values
plt.plot(df["value"], label="Original")
plt.plot(forecast, label="Forecast")
plt.legend()
plt.show()
