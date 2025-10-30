# debug_model_check.py
import pickle
from pathlib import Path

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "cyber_model.pkl"
VECT_PATH = ROOT / "vectorizer.pkl"

print("MODEL PATH:", MODEL_PATH)
print("VECT PATH: ", VECT_PATH)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

with open(VECT_PATH, "rb") as f:
    vectorizer = pickle.load(f)

print("\nLoaded model type:", type(model))
# If classifier (sklearn), print classes_ if present
if hasattr(model, "classes_"):
    print("Model.classes_:", model.classes_)
else:
    print("Model has no attribute classes_")

# Test sentences
samples = [
    "I will kill you",         # toxic
    "You're an idiot",         # abusive
    "Have a nice day!",        # clean
    "I love this",             # clean
    "You are stupid and dumb"  # abusive
]

print("\nVectorizing and predicting samples:")
X = vectorizer.transform(samples)
print("Transformed shape:", getattr(X, "shape", "N/A"))

# raw predict
try:
    preds = model.predict(X)
    print("Predictions (predict):", preds, type(preds[0]))
except Exception as e:
    print("Error running model.predict:", e)

# If model supports predict_proba
if hasattr(model, "predict_proba"):
    try:
        probs = model.predict_proba(X)
        print("Predicted probabilities (first two rows):", probs[:2])
    except Exception as e:
        print("Error running model.predict_proba:", e)

# Print a single message transform + model output for interactive check
msg = "You are an idiot"
v = vectorizer.transform([msg])
print("\nSingle message test:", msg)
try:
    p = model.predict(v)[0]
    print("predict ->", p)
except Exception as e:
    print("predict error:", e)

# If model has a custom label mapping somewhere (common in pipeline)
print("\nIf predictions are numbers but labels expected are strings, check model or training script for mappings.")
