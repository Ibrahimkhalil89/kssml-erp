import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="KSSML ERP System", page_icon="🏭", layout="wide")

DATA_FILE = "daily_data.csv"

# ফাইল না থাকলে হেডারসহ তৈরি করবে
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Date", "Shift", "Production_KG", "Electricity_Unit", "Breakdown_Min"])
    df.to_csv(DATA_FILE, index=False)

st.markdown("<h2 style='text-align: center; color: #1E3A8A;'>🏭 Khadiza Spinning Mills Limited</h2>", unsafe_allow_html=True)

st.sidebar.markdown("### 🔒 Secure Login")
user_role = st.sidebar.selectbox("User Role", ["MD Sir", "Floor In-charge"])
password = st.sidebar.text_input("Password", type="password")

if user_role == "Floor In-charge" and password == "5678":
    st.markdown("### 📝 Daily Floor Data Entry")
    with st.form("data_entry_form"):
        col1, col2 = st.columns(2)
        entry_date = col1.date_input("Date", date.today())
        shift = col2.selectbox("Select Shift", ["Morning", "Evening", "Night"])
        production_kg = col1.number_input("Production (KG)", min_value=0.0, format="%.2f")
        electricity_unit = col2.number_input("Electricity (kWh)", min_value=0.0, format="%.2f")
        breakdown_min = col1.number_input("Breakdown (Min)", min_value=0, step=1)
        
        if st.form_submit_button("Submit Data"):
            new_data = pd.DataFrame({
                "Date": [entry_date], "Shift": [shift], "Production_KG": [production_kg],
                "Electricity_Unit": [electricity_unit], "Breakdown_Min": [breakdown_min]
            })
            # হেডারসহ ডাটা এন্ট্রি হবে
            new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
            st.success(f"✅ Data for {shift} Shift synced successfully!")

elif user_role == "MD Sir" and password == "1234":
    st.markdown("### ⚡ Shift-wise Performance Overview")
    try:
        # হেডারসহ ফাইল পড়ার নিশ্চয়তা
        df = pd.read_csv(DATA_FILE)
        # যদি হেডার না থাকে, তবে ম্যানুয়ালি হেডার সেট করে দেবে
        if list(df.columns) != ["Date", "Shift", "Production_KG", "Electricity_Unit", "Breakdown_Min"]:
            df = pd.read_csv(DATA_FILE, names=["Date", "Shift", "Production_KG", "Electricity_Unit", "Breakdown_Min"], header=0)
        
        if not df.empty:
            selected_shift = st.selectbox("Filter by Shift", ["All", "Morning", "Evening", "Night"])
            if selected_shift != "All":
                df = df[df["Shift"] == selected_shift]
            st.dataframe(df, use_container_width=True)
            st.bar_chart(df.groupby("Shift")["Production_KG"].sum())
        else:
            st.info("No data available.")
    except:
        st.error("Data error! Reset recommended.")
