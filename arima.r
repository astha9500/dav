# --- EXPERIMENT: ARIMA TIME SERIES IN R ---
# DESCRIPTION:
# This experiment demonstrates time series forecasting using the built-in 
# 'arima' function in R.
#
# FORMULA:
# ARIMA(p, d, q)
# p = lags of dependent variable; d = degree of differencing; q = lags of errors.
#
# VIVA POINTS & ANSWERS:
# - Q1: How do you check for stationarity in R?
#   A: We use the 'Augmented Dickey-Fuller (ADF)' test. If the p-value is 
#      less than 0.05, the data is stationary.
# - Q2: What is the 'ts()' function?
#   A: It converts data into a 'Time Series' object, where you can define 
#      the frequency (e.g., frequency=12 for monthly data).
# - Q3: What is the significance of the `predict()` function's `n.ahead` parameter?
#   A: It specifies how many time steps into the future you want to forecast 
#      (e.g., n.ahead=5 predicts the next 5 days/months).
# - Q4: What is the 'Residuals' plot used for?
#   A: To check if your model is good. Ideally, residuals should be random 
#      (white noise); if you see patterns in residuals, your model missed something.
# - Q5: difference between ARIMA and SARIMA?
#   A: SARIMA is Seasonal ARIMA, which includes additional terms to handle 
#      repeating seasonal cycles (like high ice cream sales every summer).
# ---------------------------------------------------
#
# ---------------------------------------------------
# Load data
data <- read.csv("data.csv")

# Convert to time series (VERY IMPORTANT)
ts_data <- ts(data$value)

# Fit ARIMA model
model <- arima(ts_data, order=c(1,1,1))

# Forecast next 5 values
forecast <- predict(model, n.ahead=5)

# Print forecast
print(forecast$pred)

# Plot
plot(ts_data, main="Time Series")
lines(forecast$pred, col="red")
