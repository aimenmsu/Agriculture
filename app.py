import streamlit as st
import pickle
import pandas as pd

model = pickle.load(open('land_suitability_model.pkl', 'rb'))

st.title("🌾 Agricultural Land Suitability Predictor")

col1, col2 = st.columns(2)
with col1:
    n = st.number_input("Nitrogen (N)", 0, 300, 90)
    p = st.number_input("Phosphorus (P)", 0, 300, 42)
    k = st.number_input("Potassium (K)", 0, 300, 43)
    ph = st.slider("Soil pH", 0.0, 14.0, 6.5)

with col2:
    temperature = st.number_input("Temperature (°C)", 0.0, 50.0, 25.0)
    humidity = st.number_input("Humidity (%)", 0.0, 100.0, 70.0)
    rainfall = st.number_input("Rainfall (mm)", 0.0, 5000.0, 1000.0)

if st.button("🔍 Predict Suitability", type="primary"):
    input_data = pd.DataFrame([[n, p, k, temperature, humidity, ph, rainfall]],
                               columns=['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall'])
    prediction = model.predict(input_data)[0]
    confidence = max(model.predict_proba(input_data)[0]) * 100
    
    if prediction == "Highly Suitable":
        st.success(f"✅ {prediction} — {confidence:.1f}% confidence")
        st.balloons()
    elif prediction == "Moderately Suitable":
        st.warning(f"⚠️ {prediction} — {confidence:.1f}% confidence")
    else:
        st.error(f"❌ {prediction} — {confidence:.1f}% confidence")