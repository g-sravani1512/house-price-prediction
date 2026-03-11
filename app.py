""" 
This module performs house price prediction using a trained model.
It reads cleaned data, takes user input, and outputs predicted prices.
"""
import pickle as pk  # standard lib first
import pandas as pd  # third-party
import streamlit as st

model = pk.load(
    open(
        r'D:\House_price_prediction\House_prediction_model.pkl',
        'rb'
    )
)


st.header('Bangalore House prices predictor')
data = pd.read_csv(r'D:\House_price_prediction\Cleaned_data.csv')


loc = st.selectbox('Choose the location', data['location'].unique())
sqft = st.number_input('Enter total sqft')
beds = st.number_input('Enter No of bedrooms')
bath = st.number_input('Enter No of bathrooms')
balc = st.number_input('Enter No of balconies')


input_df = pd.DataFrame(
    [[loc, sqft, bath, balc, beds]],
    columns=[
        'location',
        'total_sqft',
        'bath',
        'balcony',
        'bedrooms'
    ]
)


if st.button("predict price"):
    output = model.predict(input_df)
    OUT_STR = 'price of the House is : ' + str(output[0]*100000)
    st.success(OUT_STR)
