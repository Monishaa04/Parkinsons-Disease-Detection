import streamlit as st
import requests

st.set_page_config(page_title="Parkinson's Disease Prediction", page_icon="🧠")
st.title("Parkinson's Disease Prediction App")
st.write("Fill in the patient details below to get prediction result")

# 👉 Your feature names (same order as training)
feature_names = [
    "Age", "Gender", "Ethnicity", "EducationLevel", "BMI",
    "Smoking", "AlcoholConsumption", "PhysicalActivity", "DietQuality",
    "SleepQuality", "FamilyHistoryParkinsons", "TraumaticBrainInjury",
    "Hypertension", "Diabetes", "Depression", "Stroke",
    "SystolicBP", "DiastolicBP", "CholesterolTotal", "CholesterolLDL",
    "CholesterolHDL", "CholesterolTriglycerides", "UPDRS", "MoCA",
    "FunctionalAssessment", "Tremor", "Rigidity", "Bradykinesia",
    "PosturalInstability", "SpeechProblems", "SleepDisorders", "Constipation"
]

# Create input fields dynamically
inputs = {}
for feature in feature_names:
    inputs[feature] = st.number_input(feature, value=0.0)

# Button to make prediction
if st.button("🔮 Predict"):
    try:
        response = requests.post("http://127.0.0.1:5000/predict", json=inputs)
        if response.status_code == 200:
            result = response.json()
            if "error" in result:
                st.error(f"❌ Error: {result['error']}")
            else:
                st.success(f"Prediction: {result['result_text']}")
                st.write(f"🟩 Probability (No PD): {result['probability_no_PD']}")
                st.write(f"🟥 Probability (PD): {result['probability_PD']}")
        else:
            st.error(f"Server returned status code: {response.status_code}")
    except Exception as e:
        st.error(f"⚠️ Could not connect to backend: {e}")
