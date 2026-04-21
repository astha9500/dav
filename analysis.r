# --- EXPERIMENT: DATA ANALYSIS IN R (TIDYVERSE) ---
# DESCRIPTION:
# This experiment uses the 'Tidyverse' ecosystem (dplyr, tidyr, stringr) 
# for powerful data manipulation and cleaning.
#
# KEY PACKAGES:
# 1. dplyr: For data manipulation (filter, select, mutate, summarize).
# 2. tidyr: For tidying data (pivot_longer, separate).
# 3. lubridate: For handling dates and times easily.
# 4. purrr: For functional programming (mapping functions to lists).
#
# VIVA POINTS & ANSWERS:
# - Q1: What makes R different from Python for Data Analysis?
#   A: R was built specifically for statisticians. It has better native support 
#      for statistical models and a more comprehensive selection of stats 
#      packages like Tidyverse.
# - Q2: What is a 'Pipe' (%>%) in R?
#   A: Provided by the 'magrittr' package, the pipe passes the result of the 
#      left side to the first argument of the function on the right side. 
#      It makes code much more readable.
# - Q3: difference between `select()` and `filter()` in dplyr?
#   A: `select()` is used to pick specific COLUMNS. `filter()` is used to pick 
#      specific ROWS based on conditions.
# - Q4: what is `pivot_wider()` and `pivot_longer()`?
#   A: These are used for Reshaping data. `longer` consolidates multiple columns 
#      into rows; `wider` expands rows into multiple columns.
# - Q5: What is 'Vectorization' in R?
#   A: It means operations are naturally applied to every element in a vector 
#      simultaneously, which is much faster than using manual for-loops in R.
# ---------------------------------------------------
#
# ---------------------------------------------------

# ---------------- LOAD DATA ----------------
data <- tryCatch({
  read.csv("data.csv")
}, error = function(e){
  data.frame(a=1:10, b=11:20)
})

if(nrow(data) == 0){
  data <- data.frame(a=1:10, b=11:20)
}

# ---------------- dplyr ----------------
suppressMessages(library(dplyr))

d1 <- data

# Select numeric columns safely
num_cols <- names(d1)[sapply(d1, is.numeric)]

if(length(num_cols) > 0){
  col <- num_cols[1]
  d2 <- filter(d1, !is.na(.data[[col]]))
  d3 <- mutate(d2, new_col = 1)
  d4 <- arrange(d3, new_col)
  d5 <- summarise(d4, count = n())
  print(d5)
}

# ---------------- tidyr ----------------
suppressMessages(library(tidyr))

toy_df <- data.frame(id="1_a", val_1=1, val_2=2)

t1 <- drop_na(toy_df)
t2 <- replace_na(toy_df, list(val_1=0))
t3 <- pivot_longer(toy_df, cols=c(val_1,val_2))
t4 <- pivot_wider(t3, names_from=name, values_from=value)
t5 <- separate(toy_df, id, into=c("id_num","id_char"), sep="_")

# ---------------- stringr ----------------
suppressMessages(library(stringr))

s1 <- str_length("hello")
s2 <- str_to_lower("HELLO")
s3 <- str_to_upper("hello")
s4 <- str_detect("hello","e")
s5 <- str_replace("hello","e","A")

# ---------------- lubridate ----------------
suppressMessages(library(lubridate))

l1 <- ymd("2020-01-01")
l2 <- month(l1)
l3 <- year(l1)
l4 <- day(l1)
l5 <- today()

# ---------------- purrr ----------------
suppressMessages(library(purrr))

p1 <- map(1:3, ~ .x*2)
p2 <- map_dbl(1:3, as.numeric)
p3 <- map_chr(1:3, as.character)
p4 <- map_lgl(1:3, ~ .x > 1)
p5 <- keep(1:5, ~ .x > 3)

print("Analysis executed successfully")