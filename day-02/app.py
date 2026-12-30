# Day 2: Tip Calculator
import streamlit as st

st.set_page_config(page_title="Tip Calculator", page_icon="🧾")
st.title("Tip Calculator")
st.write("Calculate the tip and split the bill equally.")

# Collect numerical input from the user.
bill = st.number_input("Total bill ($)", min_value=0.0, value=100.0, step=0.01, format="%.2f")
tip = st.selectbox("Tip percentage (%)", [10, 12, 15])
people = st.number_input("Number of people", min_value=1, value=2, step=1)

if st.button("Calculate"):
    # Calculate the tip, total, and individual share.
    tip_amount = bill * tip / 100
    total_bill = bill + tip_amount
    bill_per_person = total_bill / people
    final_amount = round(bill_per_person, 2)

    st.metric("Each person should pay", f"${final_amount:,.2f}")
    st.write(f"Tip amount: ${tip_amount:,.2f}")
    st.write(f"Total including tip: ${total_bill:,.2f}")
