import pandas as pd
import joblib  # Import joblib directly

# Load the dataset
df = pd.read_csv("cyberbullying_dataset.csv")  # Use your existing dataset

# Inspect the dataset
print("Columns in dataset:", df.columns)
print(df.head())

# Access a specific row (optional)
row = df.iloc[0]
msg = row['headline']  # Replace 'headline' with the actual column name if different
print(f"Sample message: {msg}")

# Load the pre-trained model and vectorizer
model = joblib.load("cyber_model.pkl")  # Use the correct filename for your model
vectorizer = joblib.load("vectorizer.pkl")  # Use the correct filename for your vectorizer

# Iterate through the dataset and make predictions
for i, row in df.iterrows():
    msg = row['headline']  # Use 'headline' for the text data
    pred = model.predict(vectorizer.transform([msg]))[0]
    if int(pred) == -1:
        print(f"Message: {msg} | Prediction: Cyberbullying (-1)")
    else:
        print(f"Message: {msg} | Prediction: Not Cyberbullying (0)")