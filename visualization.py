# --- EXPERIMENT: DATA VISUALIZATION ---
# DESCRIPTION:
# This experiment demonstrates how to visualize data using multiple Python 
# libraries: Matplotlib (Basic), Seaborn (Statistical), Plotly (Interactive), 
# and Altair (Declarative).
#
# KEY LIBRARIES:
# 1. Matplotlib: The foundation for plotting in Python.
# 2. Seaborn: High-level interface, great for heatmaps/statistical plots.
# 3. Plotly: Creates interactive graphs that you can zoom/hover on.
# 4. Altair: Uses a JSON-based schema for clean, concise graphics.
#
# VIVA POINTS & ANSWERS:
# - Q1: Which library is best for deep statistical analysis visualizations?
#   A: Seaborn. It is built on top of Matplotlib and integrates tightly 
#      with Pandas, allowing for complex plots like Heatmaps and Pairplots 
#      with very few lines of code.
# - Q2: What is the benefit of Plotly over Matplotlib?
#   A: Plotly.express creates high-fidelity interactive plots where you can 
#      zoom, hover for details, and toggle categories, which is impossible 
#      with static Matplotlib/Seaborn plots.
# - Q3: When do you use a Histogram vs a Bar Chart?
#   A: A Histogram is for continuous numerical data (shows distribution/freq). 
#      A Bar Chart is for categorical data (compares different groups).
# - Q4: What is a 'Box Plot' (Whisker Plot)?
#   A: It shows the distribution of data based on a five-number summary: 
#      minimum, first quartile (Q1), median, third quartile (Q3), and maximum. 
#      It identifies outliers clearly.
# - Q5: What is a 'Correlation Heatmap'?
#   A: A graph where the correlation between multiple variables is represented 
#      by color. It helps identify which features are strongly related.
# ---------------------------------------------------
#
# ---------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
import altair as alt

try:
    df = pd.read_csv("data.csv")
    if df.empty or 'x' not in df.columns or 'y' not in df.columns:
        df = pd.DataFrame({'x': range(10), 'y': range(10,20)})
except:
    df = pd.DataFrame({'x': range(10), 'y': range(10,20)})

# 1. Matplotlib
plt.figure()
plt.plot(df["x"],df["y"])
plt.title("Matplotlib Line Plot")
plt.show()

# 2. Seaborn
sns.set_theme()
plt.figure()
sns.scatterplot(data=df,x="x",y="y")
plt.title("Seaborn Scatter")
plt.show()

# 3. Plotly Express
fig=px.scatter(df,x="x",y="y",title="Plotly Scatter")
fig.show()

# 4. Plotly Graph Objects
fig_go=go.Figure()
fig_go.add_trace(go.Scatter(x=df["x"],y=df["y"],mode="lines"))
fig_go.update_layout(title="GO Plot")
fig_go.show()

# 5. Altair
chart=alt.Chart(df).mark_point().encode(x='x',y='y')
chart.save("chart.html")

print("Visualization completed")