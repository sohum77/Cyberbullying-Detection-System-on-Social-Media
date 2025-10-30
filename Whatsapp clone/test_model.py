import pickle
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

with open(BASE_DIR / "cyber_model.pkl", "rb") as f:
    model = pickle.load(f)
with open(BASE_DIR / "vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

texts = [
    "You are so dumb!",
    "Have a great day ahead!",
    "I hate you so much!",
    "Let's meet tomorrow for lunch."
]

X = vectorizer.transform(texts)
predictions = model.predict(X)

for text, pred in zip(texts, predictions):
    label = "CYBERBULLYING" if pred in [1, -1] else "CLEAN"
    print(f"Text: {text}\n→ Prediction: {label} ({pred})\n")
