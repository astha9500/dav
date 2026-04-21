# --- EXPERIMENT: ADVANCED DATA VISUALIZATION IN R ---
# DESCRIPTION:
# This experiment demonstrates how to plot using Base R, ggplot2 (The Grammar 
# of Graphics), Lattice, and Plotly (Interactive).
#
# LIBRARIES:
# 1. Base R: Standard plotting (fast but less customizable).
# 2. ggplot2: Most popular. Uses 'layers' (aes + geom).
# 3. Lattice: Great for multi-panel conditioned plots.
# 4. Plotly: Creates web-based interactive plots.
#
# VIVA POINTS & ANSWERS:
# - Q1: What is 'ggplot2' and why is it so popular?
#   A: It is based on the 'Grammar of Graphics'. It allows you to build plots 
#      atomically by adding layers (Data + Aesthetics + Geometries).
# - Q2: What are 'Aesthetics' (aes)?
#   A: Mapping of data variables to visual properties (column 'x' to X-axis, 
#      column 'cyl' to Color, etc.).
# - Q3: What are 'Geometries' (geoms)?
#   A: The actual marks on the plot (geom_point for scatter, geom_line for line, 
#      geom_bar for bar chart).
# - Q4: difference between a Histogram and a Boxplot?
#   A: Histogram shows 'Shape' of distribution (Normal, Skewed). Boxplot 
#      shows 'Summary' of data (Median, Outliers, spread).
# - Q5: What is 'Faceting' in R?
#   A: Creating multiple sub-plots (small multiples) side-by-side based 
#      on a categorical variable.
# ---------------------------------------------------
#
# ---------------------------------------------------

# ---------------- RUN COMMAND ----------------
# PowerShell: Rscript visualization.R
# OR: & "C:\Program Files\R\R-4.5.3\bin\Rscript.exe" visualization.R

# ---------------- LOAD DATA ----------------
data <- tryCatch(read.csv("data.csv"), error=function(e) data.frame(x=1:10,y=11:20))

if(nrow(data)==0 || !("x" %in% colnames(data))) {
  data <- data.frame(x=1:10,y=11:20)
}

# ---------------- BASE R PLOTS ----------------
plot(data$x,data$y,main="Base R Scatter",col="blue")
hist(data$y,main="Base R Histogram",col="lightblue")
boxplot(data$x,main="Base R Boxplot",col="pink")
barplot(data$y,main="Base R Bar Plot",col="green")

# ---------------- ggplot2 ----------------
library(ggplot2)

ggplot(data,aes(x,y))+geom_point()+ggtitle("Scatter Plot")
ggplot(data,aes(x,y))+geom_line()+ggtitle("Line Plot")
ggplot(data,aes(y))+geom_histogram(fill="blue")

# ---------------- lattice ----------------
library(lattice)

xyplot(y~x,data=data)
histogram(~y,data=data)
bwplot(y~x,data=data)

# ---------------- plotly ----------------
library(plotly)

plot_ly(data,x=~x,y=~y,type="scatter",mode="markers")
plot_ly(data,x=~y,type="histogram")

print("Visualization Completed Successfully")

