# Day 1 project: Band Name Generator (web app)
import streamlit as st

st.title("Band Name Generator")
st.write("Welcome to the Band Name Generator!")

city = st.text_input("What's the name of the city you grew up in?")
pet = st.text_input("What's your pet's name?")

if st.button("Generate band name"):
    if city and pet:
        st.success(f"Your band name is: {city} {pet}")
    else:
        st.warning("Please complete both fields.")
