# --- EXPERIMENT: TEXT MINING & SENTIMENT IN R ---
# DESCRIPTION:
# This experiment uses 'syuzhet' for sentiment and 'tm' (Text Mining) 
# for building a Naive Bayes classifier.
#
# KEY STEPS:
# 1. Corpus Creation: Grouping text documents together.
# 2. DTM (Document-Term Matrix): A matrix where rows are docs and cols are words.
# 3. Classification: Predicting labels (Spam/Ham) using probability.
#
# VIVA POINTS & ANSWERS:
# - Q1: What is a 'Corpus' in R?
#   A: A structured collection of text documents. It is the primary data type 
#      for the `tm` package.
# - Q2: What does a 'Document-Term Matrix' (DTM) represent?
#   A: It's a table where each row is a email/text and each column is a word. 
#      The cells contain the number of times a word appears in that document.
# - Q3: Why do we use `as.factor()` for labels?
#   A: R needs target labels to be "Factors" (categorical types) for 
#      Classification models to work correctly.
# - Q4: What is 'TF-IDF'?
#   A: Term Frequency-Inverse Document Frequency. It weighs words based on 
#      how frequent they are in one doc, but how rare they are across all docs 
#      (helps find unique, important words).
# - Q5: What is 'Syuzhet' used for?
#   A: It is an R package used to extract sentiment and sentiment-derived 
#      plot trajectories from text based on lexicons.
# ---------------------------------------------------
#
# ---------------------------------------------------

# ---------------- LOAD DATA ----------------
data <- tryCatch({
  read.csv("data.csv", stringsAsFactors = FALSE)
}, error = function(e){
  data.frame(
    text = c("I love this","Bad product","Amazing","Worst"),
    label = c("ham","spam","ham","spam")
  )
})

if(nrow(data) == 0){
  data <- data.frame(
    text = c("I love this","Bad product","Amazing","Worst"),
    label = c("ham","spam","ham","spam")
  )
}

# ---------------- FIND TEXT COLUMN ----------------
text_col <- names(data)[sapply(data, is.character)][1]

if(is.na(text_col)){
  stop("No text column found")
}

# ---------------- SENTIMENT ----------------
library(syuzhet)

sentiment <- get_sentiment(data[[text_col]])
print("\n--- SENTIMENT ---")
print(sentiment)

# ---------------- SPAM CLASSIFICATION ----------------
if("label" %in% names(data)){
  library(tm)
  library(e1071)

  corpus <- Corpus(VectorSource(data[[text_col]]))
  dtm <- DocumentTermMatrix(corpus)
  dtm <- as.matrix(dtm)

  model <- naiveBayes(dtm, as.factor(data$label))
  pred <- predict(model, dtm)

  print("\n--- SPAM PREDICTION ---")
  print(pred)
} else {
  print("\nNo label column → Skipping spam classification")
}

# ---------------- WORD CLOUD ----------------
library(wordcloud)

text <- paste(data[[text_col]], collapse=" ")
words <- table(strsplit(text, " ")[[1]])

wordcloud(names(words), words)

print("\nExecution Completed")