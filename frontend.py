import streamlit as st
import numpy as np
import pickle

st.set_page_config(page_title="Diabetes Predictor App")

# Load the model
with open('Diabetes_Project (1).pkl', 'rb') as f:
    model = pickle.load(f)

st.title("Welcome To Diabetes Predictor App")

col1, col2 = st.columns(2)

with col1:
    insulin = st.number_input("Insulin", min_value=0, max_value=846, step=1)
    bmi = st.number_input("BMI", min_value=0.0, max_value=67.1, step=0.1)
    dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0, max_value=3.0, step=0.01)
    age = st.number_input("Age", min_value=0, max_value=100, step=1)

with col2:
    pregnancies = st.number_input("Pregnancies", min_value=0, max_value=17, step=1)
    glucose = st.number_input("Glucose", min_value=0, max_value=200, step=1)
    bp = st.number_input("Blood Pressure", min_value=0, max_value=122, step=1)
    skin_thickness = st.number_input("Skin Thickness", min_value=0, max_value=99, step=1)

if st.button("Submit"):
    # Store inputs in a dictionary
    input_values = {
        "Pregnancies": pregnancies,
        "Glucose": glucose,
        "Blood Pressure": bp,
        "Skin Thickness": skin_thickness,
        "Insulin": insulin,
        "BMI": bmi,
        "Diabetes Pedigree Function": dpf,
        "Age": age
    }

    # Check for missing/zero values
    missing_fields = [key for key, value in input_values.items() if value == 0]

    if missing_fields:
        st.warning(f"Please fill these fields with valid values: {', '.join(missing_fields)}")
    else:
        # Convert to numpy array
        input_data = np.array([list(input_values.values())])
        prediction = model.predict(input_data)

        if prediction[0] == 1:
            st.error("The person is likely to have Diabetes.")
        else:
            st.success("The person is not likely to have Diabetes.")
