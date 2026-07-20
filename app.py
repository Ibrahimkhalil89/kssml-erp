import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="KSSML ERP", layout="wide")

DATA_FILE = "daily_data.csv"

# কলামের নামগুলো ফিক্সড করে দিচ্ছি
COLUMNS = ["Date", "Shift", "Production_KG", "Electricity_Unit", "Breakdown_Min"]

# ফাইল না থাকলে নতুন করে তৈরি হবে
if not os.path.exists(DATA_FILE):
    pd.DataFrame(columns=COLUMNS).to_csv(DATA_FILE, index=False)

st.title("🏭 Khadiza Spinning Mills Limited")

user_role = st.sidebar.selectbox("User Role", ["MD Sir", "Floor In-charge"])
password = st.sidebar.text_input("Password", type="password")

if user_role == "Floor In-charge" and password == "5678":
    with st.form("entry_form", clear_on_submit=True):
        entry_date = st.date_input("Date", date.today())
        shift = st.selectbox("Shift", ["Morning", "Evening", "Night"])
        prod = st.number_input("Production (KG)", min_value=0.0)
        elec = st.number_input("Electricity (kWh)", min_value=0.0)
        breakd = st.number_input("Breakdown (Min)", min_value=0)
        
        if st.form_submit_button("Submit"):
            new_row = pd.DataFrame([[entry_date, shift, prod, elec, breakd]], columns=COLUMNS)
            new_row.to_csv(DATA_FILE, mode='a', header=False, index=False)
            st.success("Data Saved!")

elif user_role == "MD Sir" and password == "1234":
    st.subheader("📊 Performance Overview")
    try:
        # ফাইলটি পড়ছি এবং কলাম নিশ্চিত করছি
        df = pd.read_csv(DATA_FILE, names=COLUMNS, header=0)
        
        if not df.empty:
            st.dataframe(df, use_container_width=True)
            st.bar_chart(df.groupby("Shift")["Production_KG"].sum())
        else:
            st.write("No data found.")
    except Exception:
        st.error("Data error! Please click the button below to reset the database file.")
        if st.button("Fix Database (Reset)"):
            if os.path.exists(DATA_FILE):
                os.remove(DATA_FILE)
            st.rerun()
