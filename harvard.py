import streamlit as st
import pandas as pd
st.set_page_config(page_title="Metabolic Intelligence", layout="centered")

st.title("🧬 Metabolic Intelligence Analytics")
st.caption("Advanced biometric optimization framework.")
with st.container(border=True):
    st.markdown("#### 📋 Input Metrics")
    weight = st.number_input("Weight (kg):", value=70.0)
    height = st.number_input("Height (cm):", value=175)
    age = st.number_input("Age:", value=18)
    bmr = 88.362 + (13.397 * weight) + (4.799 * height) - (5.677 * age)

if st.button("Analyze Metabolism", type="primary"):
    st.markdown("### 📊 Diagnostic Results")
    col1, col2 = st.columns(2)
    with col1:
        st.metric(label="Basal Metabolic Rate", value=f"{bmr:,.0f} kcal")
    with col2:
        st.metric(label="Status", value="Optimal 🔥")
        st.markdown("#### 🏃‍♂️ Daily Activity Projections")
    data = pd.DataFrame(
        [bmr, bmr * 1.2, bmr * 1.5],
        index=["Rest (BMR)", "Moderate Activity", "High Intensity"],
        columns=["Kcal"]
    )
    st.line_chart(data)