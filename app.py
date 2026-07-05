import streamlit as st
st.title("Wine Quality Prediction")
age=st.number_input("Enter age of wine in years:",min_value =15)
weight=st.number_input("Enter weight of wine in years:",min_value=0.0)
if st.button("Predict BP"):
    st.write("Age:", age)
    st.write("Weight:", weight)

    prediction = age + weight   # Dummy calculation

    st.success(f"Prediction: {prediction}")