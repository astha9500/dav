# --- EXPERIMENT: TIME SERIES DECOMPOSITION IN R ---
# DESCRIPTION:
# This experiment performs moving average filters to identify trends 
# and smoothing patterns in R.
#
# FUNCTIONS:
# 1. filter(): Used here for moving average (rep(1/5, 5) means equal weight to 5 points).
# 2. lag(): Shifts the time series to create a forecast point.
# 3. plot(): Generates the visual time series graph.
#
# VIVA POINTS & ANSWERS:
# - Q1: What is 'Rolling Mean' or 'Moving Average'?
#   A: A technique to smooth data by averaging points in a fixed-size window. 
#      It reduces noise and reveals the underlying Trend.
# - Q2: How does the `filter()` function work for smoothing?
#   A: In time series, it applies a weight vector (like 1/5 for each of 5 points) 
#      to calculate a local average for each point in the timeline.
# - Q3: What is 'Seasonality'?
#   A: Repeated patterns that occur at fixed time intervals (e.g. quarterly sales peaks).
# - Q4: What is a 'Naive Forecast'?
#   A: Predicting that the next value will be exactly the same as the current 
#      value. (Uses `lag()`).
# - Q5: Why is time series data unique?
#   A: It is 'ordered' data. Unlike other datasets, the sequence of row 
#      points matters crucially for analysis.
# ---------------------------------------------------
#
# ---------------------------------------------------
# Load dataset
data <- read.csv("data.csv")

# Convert date column
data$date <- as.Date(data$date)

# Create time series object
ts_data <- ts(data$value)

# 1. Plot original time series
plot(ts_data, main="Time Series Analysis", col="blue")

# 2. Trend (Moving Average)
trend <- stats::filter(ts_data, rep(1/5, 5), sides=2)
lines(trend, col="red")

# 3. Simple smoothing (Moving Average)
smooth <- stats::filter(ts_data, rep(1/3, 3), sides=2)
lines(smooth, col="green")

# 4. Simple forecast (lag)
forecast <- stats::lag(ts_data, -1)

print("Time Series Analysis Completed")