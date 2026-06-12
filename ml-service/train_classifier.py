import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder
from xgboost import XGBClassifier
import joblib

# Load CSV dataset
df = pd.read_csv("classification_data.csv")

# Combine useful text columns
df["combined_text"] = (
    df["vendor"].astype(str) + " " +
    df["description"].astype(str) + " " +
    df["amount"].astype(str)
)

# Convert text into TF-IDF features
tfidf = TfidfVectorizer()
X = tfidf.fit_transform(df["combined_text"])

# Encode target labels
label_encoder = LabelEncoder()
y = label_encoder.fit_transform(df["category"])

# Train model
model = XGBClassifier()
model.fit(X, y)

# Save trained model + vectorizer + label encoder
joblib.dump(model, "model/classifier.pkl")
joblib.dump(tfidf, "model/tfidf.pkl")
joblib.dump(label_encoder, "model/label_encoder.pkl")

print("Classifier model trained and saved successfully!")