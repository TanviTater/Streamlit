import streamlit as st
from datetime import date

st.title("Calculator")

today = date.today()

dob = st.date_input("Enter your Date of Birth", min_value=date(1925, 1, 1), max_value=today)

st.write(f"Your date of birth is {dob}")

age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))

st.write(f"Your age is {age} years")