import streamlit as st
import pickle

# Load Model
with open("cab_model.pkl", "rb") as f:
    model = pickle.load(f)

st.set_page_config(page_title="Cab Fare Prediction", page_icon="🚖")

st.title("🚖 Cab Fare Prediction")

distance = st.number_input("Distance (km)", min_value=0.0)

duration = st.number_input("Duration (minutes)", min_value=0.0)

if st.button("Predict Fare"):

    prediction = model.predict([[distance, duration]])

    st.success(f"Estimated Fare: ₹ {prediction[0]:.2f}")