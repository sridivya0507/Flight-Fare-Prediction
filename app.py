import streamlit as st
import pickle
import numpy as np

# Load model (place the .pkl file in the same directory)
with open("rf_model.pk1", "rb") as f:
    model = pickle.load(f)

# Add mappings for Airline and Destination as used in training
airline_map = {'Trujet':0,'SpiceJet':1,'Air Asia':2,'IndiGo':3,'GoAir':4, 'Vistara':5,'Vistara Premium economy':6,'Air India':7,'Multiple carriers':8,'Multiple carriers Premium economy':9,'Jet Airways':10,'Jet Airways Business':11}
destination_map = {'Kolkata':0,'Hyderabad':1,'Delhi':2,'Banglore':3,'Cochin':4}

# Collect user inputs
st.title("Flight Price Predictor")

Airline = st.selectbox("Airline", list(airline_map.keys()))
Destination = st.selectbox("Destination", list(destination_map.keys()))
TotalStops = st.number_input("Total Stops", min_value=0, max_value=4)
Journeyday = st.number_input("Journey Day", min_value=1, max_value=31)
Journeymonth = st.number_input("Journey Month", min_value=1, max_value=12)
DepTimehour = st.number_input("Departure Hour", min_value=0, max_value=23)
DepTimemin = st.number_input("Departure Min", min_value=0, max_value=59)
ArrivalTimehour = st.number_input("Arrival Hour", min_value=0, max_value=23)
ArrivalTimemin = st.number_input("Arrival Min", min_value=0, max_value=59)
Durationhour = st.number_input("Duration, Hours", min_value=0)
Durationmin = st.number_input("Duration, Minutes", min_value=0)
Durationtotalmins = st.number_input("Total Duration (mins)", min_value=0)

# One-hot encoding for Source
Source = st.selectbox("Source", ["Banglore", "Kolkata", "Delhi", "Chennai", "Mumbai"])
source_encoded = [1 if Source==city else 0 for city in ["Banglore", "Kolkata", "Delhi", "Chennai", "Mumbai"]]

if st.button("Predict"):
    X = [[
        airline_map[Airline],
        destination_map[Destination],
        TotalStops,
        Journeyday, Journeymonth,
        DepTimehour, DepTimemin,
        ArrivalTimehour, ArrivalTimemin,
        Durationhour, Durationmin, Durationtotalmins,
        *source_encoded
    ]]
    prediction = model.predict(X)
    st.subheader(f"Predicted Flight Price: ₹ {prediction[0]:.2f}")
