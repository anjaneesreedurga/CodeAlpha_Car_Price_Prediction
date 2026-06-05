import streamlit as st
import pandas as pd
import pickle

model = pickle.load(open("car_model.pkl", "rb"))

st.title("Car Price Prediction")

year = st.number_input(
    "Manufacturing Year",
    min_value=2000,
    max_value=2026,
    value=2018
)

present_price = st.number_input(
    "Present Price (Lakhs)",
    min_value=0.0
)

driven_kms = st.number_input(
    "Driven Kilometers",
    min_value=0
)

owner = st.selectbox(
    "Number of Previous Owners",
    [0, 1, 2, 3]
)

fuel_type = st.selectbox(
    "Fuel Type",
    ["Petrol", "Diesel", "CNG"]
)

selling_type = st.selectbox(
    "Seller Type",
    ["Dealer", "Individual"]
)

transmission = st.selectbox(
    "Transmission",
    ["Manual", "Automatic"]
)

if st.button("Predict Price"):

    age = 2026 - year

    input_data = {

        'Year': year,
        'Present_Price': present_price,
        'Driven_kms': driven_kms,
        'Owner': owner,
        'Age': age,
        'Fuel_Type_Diesel': 1 if fuel_type == 'Diesel' else 0,
        'Fuel_Type_Petrol': 1 if fuel_type == 'Petrol' else 0,
        'Selling_type_Individual': 1 if selling_type == 'Individual' else 0,
        'Transmission_Manual': 1 if transmission == 'Manual' else 0
    }

    input_df = pd.DataFrame([input_data])

    prediction = model.predict(input_df)

    st.success(
        f"Estimated Selling Price: ₹ {prediction[0]:.2f} Lakhs"
    )