import pickle

# Load model
with open("../data/fake_news_model.pkl", "rb") as f:
    model, vectorizer = pickle.load(f)

# User input
text = input("Enter news text: ")

X = vectorizer.transform([text])
prediction = model.predict(X)[0]

if prediction == 1:
    print("❌ Fake News")
else:
    print("✅ Real News")
