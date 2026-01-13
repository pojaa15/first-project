import streamlit as st

st.write("some basic commands like sliders, buttons,etc.")  
age= st.slider("This is a slider", 0, 100,)
city= st.selectbox("Select your city", ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"])

if st.button("show details"):
    st.write("age:", age)
    st.write("city:", city)