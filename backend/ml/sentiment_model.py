import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

print("Loading and training emotion model...")

# Load dataset
data = pd.read_csv("EmotionDetection.csv")

# Features and labels
X = data["text"]
y = data["Emotion"]

# Create pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Train model
model.fit(X, y)

print("Emotion model trained successfully.")

def predict_emotion(text):
    return model.predict([text])[0]
