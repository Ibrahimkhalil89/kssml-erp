import streamlit as st
import pandas as pd
import os
from datetime import date

st.set_page_config(page_title="KSSML ERP", layout="wide")

DATA_FILE = "daily_data.csv"
COLUMNS = ["Date", "Shift", "Production_KG", "Electricity_Unit", "Breakdown_Min"]

# ফাইল না থাকলে বা ফাইল খালি থাকলে সঠিক হেডারসহ তৈরি করবে
if not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0:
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
            # যদি ফাইলে হেডার না থাকে, তবে প্রথমবার হেডারসহ সেভ হবে
            header_needed = not os.path.exists(DATA_FILE) or os.path.getsize(DATA_FILE) == 0
            new_row.to_csv(DATA_FILE, mode='a', header=header_needed, index=False)
            st.success("Data Saved Successfully!")

elif user_role == "MD Sir" and password == "1234":
    st.subheader("📊 Performance Overview")
    
    try:
        # ফাইল রিড করার চেষ্টা
        df = pd.read_csv(DATA_FILE)
        
        # যদি কলামের সংখ্যা ঠিক না থাকে, তবে ফাইল রিসেট করে দেবে
        if list(df.columns) != COLUMNS:
            raise ValueError("Invalid columns")
            
        if df.empty:
            st.info("ℹ️ No production data submitted yet. Please submit data from the Floor In-charge panel first.")
        else:
            selected_shift = st.selectbox("Filter by Shift", ["All", "Morning", "Evening", "Night"])
            if selected_shift != "All":
                df = df[df["Shift"] == selected_shift]
            
            if not df.empty:
                st.dataframe(df, use_container_width=True)
                st.bar_chart(df.groupby("Shift")["Production_KG"].sum())
            else:
                st.info("No data available for the selected shift.")
                
    except Exception:
        # কোনো সমস্যা হলে অটোমেটিক ফাইল ঠিক করে নেবে
        pd.DataFrame(columns=COLUMNS).to_csv(DATA_FILE, index=False)
        st.warning("⚠️ Database was reset automatically due to format mismatch. Please submit new data.")
        st.rerun()
