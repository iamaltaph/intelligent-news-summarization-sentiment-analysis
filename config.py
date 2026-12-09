"""
config.py
---------
Central place for all configurable constants used across the project.
Keeping these in one file means you can change a model or a threshold
without hunting through every module.
"""

# ---- Summarization ----
# distilbart is a smaller, faster distilled version of BART trained for
# summarization. It downloads in ~1-2 minutes on a normal connection and
# runs comfortably on a laptop CPU (no GPU required).
SUMMARIZATION_MODEL = "sshleifer/distilbart-cnn-12-6"
SUMMARY_MAX_LENGTH = 130
SUMMARY_MIN_LENGTH = 30

# ---- Sentiment Analysis ----
# A DistilBERT model fine-tuned on SST-2 (movie review polarity), widely
# used as a strong general-purpose positive/negative sentiment classifier.
SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"

# ---- Extractive Question Answering ----
# A DistilBERT model fine-tuned on SQuAD (Stanford Question Answering
# Dataset). Given a question + a context passage, it extracts the answer
# span directly from the text.
QA_MODEL = "distilbert-base-cased-distilled-squad"

# ---- Keyword Extraction ----
KEYWORD_TOP_N = 10          # how many keywords/phrases to return
KEYWORD_NGRAM_MAX = 2       # allow single words and two-word phrases

# ---- App ----
APP_TITLE = "Intelligent News Summarization & Sentiment Analysis System"
