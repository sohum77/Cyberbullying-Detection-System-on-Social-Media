import pickle

# Loading the cyberbullying detection model
with open(r"D:\Sohum 8th sem\Major Project\Whatsapp dummy\cyber_model.pkl", "rb") as model_file:
    model = pickle.load(model_file)

# Loading the vectorizer
with open(r"D:\Sohum 8th sem\Major Project\Whatsapp dummy\vectorizer.pkl", "rb") as vectorizer_file:
    vectorizer = pickle.load(vectorizer_file)
