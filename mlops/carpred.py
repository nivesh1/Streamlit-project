import pandas as pd
import streamlit as st
import pickle

with open("car_pred_model", "rb") as f:
    model = pickle.load(f)
st.title("Car Price Prediction")
cars_df = pd.read_csv("./cars24-car-price.csv")
st.dataframe(cars_df.head())

col1, col2 = st.columns(2)

fuel = col2.selectbox("Select Fuel Type", cars_df.fuel_type.unique())
engine = col1.slider("Select Engine Type", 500, 5000, step=100)
transmission = col2.selectbox("Select Transmission", cars_df.transmission_type.unique())
seats = col1.selectbox("Select Number of Seats", sorted(cars_df.seats.unique()))

encode_dict = {"fuel_type": {"Petrol": 2, "Diesel": 1, "CNG": 3, "LPG": 4, "Electric": 5},
               "transmission_type": {"Manual": 1, "Automatic": 2},"seller_type": {"Individual": 2, "Dealer": 1, "Trustmark Dealer": 3}}
encoded_fueltype = encode_dict["fuel_type"][fuel]
encoded_transmissiontype = encode_dict["transmission_type"][transmission]
input_data = [2012.0, 2, 12000, encoded_fueltype,encoded_transmissiontype,19.7,engine,46.3,seats]
if st.button ("Predict Price"):
    pred = model.predict([input_data])[0]
    st.header(pred)