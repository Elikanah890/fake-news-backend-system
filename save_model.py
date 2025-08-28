# save_model.py
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB

# Load your dataset and train again OR use your notebook to get these objects
# Example: suppose you already trained in notebook and have these objects
# vectorizer = your fitted TfidfVectorizer
# nb_model = your trained MultinomialNB

# Here you should re-run training if needed, but for demo:
# Just load from old files carefully if compatible
with open("tfidf_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("fake_news_nb_model.pkl", "rb") as f:
    nb_model = pickle.load(f)

# Re-save safely using 'wb'
with open("tfidf_vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

with open("fake_news_nb_model.pkl", "wb") as f:
    pickle.dump(nb_model, f)

print("Model and vectorizer re-saved successfully!")
