# app/ml_model.py
import pickle
import os

# Paths to the saved files
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VECTORIZER_PATH = os.path.join(BASE_DIR, "../tfidf_vectorizer.pkl")
MODEL_PATH = os.path.join(BASE_DIR, "../fake_news_nb_model.pkl")

# Load TF-IDF vectorizer
with open(VECTORIZER_PATH, "rb") as f:
    vectorizer = pickle.load(f)

# Load Naive Bayes model
with open(MODEL_PATH, "rb") as f:
    nb_model = pickle.load(f)

def predict_news(news_text: str) -> str:
    """
    Predict if a news article is fake or true.
    
    Args:
        news_text (str): The news text to classify.

    Returns:
        str: 'fake' or 'true'
    """
    # Transform text
    text_features = vectorizer.transform([news_text])
    # Predict
    prediction = nb_model.predict(text_features)[0]
    return "true" if prediction == 1 else "fake"
