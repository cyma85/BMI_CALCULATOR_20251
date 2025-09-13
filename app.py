import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="⚖️", layout="centered")

# App title
st.markdown("<h1 style='text-align: center; color: #4CAF50;'>⚖️ BMI Calculator</h1>", unsafe_allow_html=True)

# User inputs
weight = st.number_input("Enter your weight (kg):", min_value=1.0, step=0.5)
height = st.number_input("Enter your height (m):", min_value=0.5, step=0.01)

# Calculate BMI
if st.button("Calculate BMI"):
    bmi = weight / (height ** 2)
    
    # Show result
    st.success(f"Your BMI is **{bmi:.2f}**")

    # BMI categories
    if bmi < 18.5:
        st.warning("You are Underweight 🥗")
    elif 18.5 <= bmi < 24.9:
        st.success("You have a Normal weight ✅")
    elif 25 <= bmi < 29.9:
        st.info("You are Overweight ⚠️")
    else:
        st.error("You are Obese 🚨")

# Footer
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: gray;'>Made with ❤️ using Streamlit</p>", unsafe_allow_html=True)
