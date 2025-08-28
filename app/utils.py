# app/utils.py

import re
import nltk
from nltk.corpus import stopwords

# Make sure stopwords are downloaded
try:
    stop_words = set(stopwords.words("english"))
except LookupError:
    nltk.download("stopwords")
    stop_words = set(stopwords.words("english"))

def clean_text(text: str) -> str:
    """
    Basic text cleaning: lowercasing, removing non-alphanumeric,
    and removing stopwords.
    """
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", "", text)  # remove punctuation
    words = [word for word in text.split() if word not in stop_words]
    return " ".join(words)
