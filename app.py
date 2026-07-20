import streamlit as st
import pandas as pd
import os
from datetime import date

# পেজ সেটআপ
st.set_page_config(page_title="KSSML ERP System", page_icon="🏭", layout="wide")

# CSS ডিজাইন
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            .stApp {background-color: #F4F6F9;}
            div[data-testid="metric-container"] {
                background-color: #FFFFFF;
                border: 1px solid #E5E7EB;
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                border-left: 5px solid #1D4ED8;
            }
            .stButton>button {background-color: #1D4ED8; color: white; border-radius: 5px; border: none; padding: 10px 20px; font-weight: bold;}
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ডাটাবেস ফাইল ম্যানেজমেন্ট
DATA_FILE = "daily_data.csv"

if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Date", "Shift", "Production_KG", "Electricity_Unit", "Breakdown_Min"])
    df.to_csv(DATA_FILE, index=False)

st.markdown("<h2 style='text-align: center; color: #1E3A8A;'>🏭 Khadiza Spinning Mills Limited</h2>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #6B7280;'>Central ERP & Monitoring System</h4>", unsafe_allow_html=True)

# সাইডবার লগইন
st.sidebar.markdown("### 🔒 Secure Login")
user_role = st.sidebar.selectbox("User Role", ["MD Sir", "Floor In-charge"])
password = st.sidebar.text_input("Password", type="password")

# ফ্লোর ইনচার্জ প্যানেল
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
            new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
            st.success(f"✅ Data for {shift} Shift synced successfully!")

# এমডি স্যার প্যানেল (এরর হ্যান্ডলিং সহ)
elif user_role == "MD Sir" and password == "1234":
    st.markdown("### ⚡ Shift-wise Performance Overview")
    
    try:
        # ভুল ডাটা থাকলে তা স্কিপ করবে
        df = pd.read_csv(DATA_FILE, on_bad_lines='skip')
        
        if not df.empty and "Shift" in df.columns:
            selected_shift = st.selectbox("Filter by Shift", ["All", "Morning", "Evening", "Night"])
            if selected_shift != "All":
                df = df[df["Shift"] == selected_shift]
            
            st.dataframe(df, use_container_width=True)
            st.markdown("### 📈 Analytics")
            st.bar_chart(df.groupby("Shift")["Production_KG"].sum())
        else:
            st.info("No valid shift-wise data available yet.")
            st.dataframe(df)
            
    except Exception as e:
        st.error("Data file error detected. Resetting may be required.")
        if st.button("Reset Data File"):
            if os.path.exists(DATA_FILE):
                os.remove(DATA_FILE)
            st.rerun()

elif password != "":
    st.error("❌ Authentication Failed!")
