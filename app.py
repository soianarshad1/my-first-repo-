import streamlit as st
import numpy as np
import joblib

model = joblib.load("abalone_model.pkl")

st.title("🐚 Abalone Age Prediction")

sex = st.selectbox("Sex", ["Male", "Female", "Infant"])
length = st.number_input("Length", 0.0, 1.0)
diameter = st.number_input("Diameter", 0.0, 1.0)
height = st.number_input("Height", 0.0, 1.0)
whole = st.number_input("Whole Weight", 0.0)
shucked = st.number_input("Shucked Weight", 0.0)
viscera = st.number_input("Viscera Weight", 0.0)
shell = st.number_input("Shell Weight", 0.0)

sex = 0 if sex=="Male" else 1 if sex=="Female" else 2

if st.button("Predict"):
    X = np.array([[sex, length, diameter, height, whole, shucked, viscera, shell]])
    rings = model.predict(X)[0]
    age = rings + 1.5
    st.success(f"Age = {age:.2f} years")
