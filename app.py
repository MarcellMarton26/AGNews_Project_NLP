
import streamlit as st
import joblib

st.title("AG News Text Classification Demo")

model = joblib.load("agnews_model.joblib")

text = st.text_area("Enter a news headline:")
labels = ["World", "Sports", "Business", "Sci/Tech"]

if st.button("Predict"):
    pred = model.predict([text])[0]
    st.write("Prediction:", labels[pred])
