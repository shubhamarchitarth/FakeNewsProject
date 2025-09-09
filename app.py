import streamlit as st
import pickle

# Load model
with open("../data/fake_news_model.pkl", "rb") as f:
    model, vectorizer = pickle.load(f)

st.title("📰 Fake News Classifier")
news = st.text_area("Paste a news article:")

if st.button("Check"):
    X = vectorizer.transform([news])
    prediction = model.predict(X)[0]
    if prediction == 1:
        st.error("❌ Fake News")
    else:
        st.success("✅ Real News")
