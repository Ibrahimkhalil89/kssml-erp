import streamlit as st
import pandas as pd
import os
from datetime import date

# পেজ সেটআপ (এটি একদম উপরে থাকতে হবে)
st.set_page_config(page_title="KSSML ERP System", page_icon="🏭", layout="wide")

# ---------------------------------------------------------
# প্রফেশনাল UI/UX ডিজাইন (Custom CSS - ম্যাজিক ট্রিক)
# ---------------------------------------------------------
hide_streamlit_style = """
            <style>
            /* Streamlit-এর ডিফল্ট মেনু ও ফুটার লুকিয়ে ফেলা হলো (হেডার রাখা হলো মোবাইলের মেনু বাটনের জন্য) */
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            
            /* অ্যাপের কর্পোরেট ব্যাকগ্রাউন্ড কালার */
            .stApp {
                background-color: #F4F6F9;
            }
            
            /* ডাটা কার্ডগুলোর প্রফেশনাল ডিজাইন */
            div[data-testid="metric-container"] {
                background-color: #FFFFFF;
                border: 1px solid #E5E7EB;
                padding: 15px;
                border-radius: 10px;
                box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
                border-left: 5px solid #1D4ED8; /* কর্পোরেট ব্লু বর্ডার */
            }
            
            /* বাটন ডিজাইন */
            .stButton>button {
                background-color: #1D4ED8;
                color: white;
                border-radius: 5px;
                border: none;
                padding: 10px 20px;
                font-weight: bold;
            }
            .stButton>button:hover {
                background-color: #1E3A8A;
                color: white;
            }
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# ডাটাবেস ফাইল
DATA_FILE = "daily_data.csv"
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Date", "Production_KG", "Electricity_Unit", "Breakdown_Min"])
    df.to_csv(DATA_FILE, index=False)

# প্রফেশনাল হেডার
st.markdown("<h2 style='text-align: center; color: #1E3A8A; margin-bottom: 0px;'>🏭 Khadiza Spinning Mills Limited</h2>", unsafe_allow_html=True)
st.markdown("<h4 style='text-align: center; color: #6B7280; margin-top: 0px; margin-bottom: 30px;'>Central ERP & Monitoring System</h4>", unsafe_allow_html=True)

# সাইডবার প্যানেল
st.sidebar.markdown("<h3 style='color: #1E3A8A;'>🔒 Secure Login</h3>", unsafe_allow_html=True)
user_role = st.sidebar.selectbox("User Role", ["MD Sir", "Floor In-charge"])
password = st.sidebar.text_input("Password", type="password")
st.sidebar.markdown("---")
st.sidebar.caption("© 2026 KSSML IT Dept.")

# ---------------------------------------------------------
# লজিক ১: ফ্লোর ইনচার্জের প্যানেল
# ---------------------------------------------------------
if user_role == "Floor In-charge":
    if password == "5678":
        st.success("✅ Login Successful! Welcome to Data Entry Portal.")
        st.markdown("### 📝 Daily Floor Data Entry")
        
        with st.form("data_entry_form"):
            col1, col2 = st.columns(2)
            entry_date = col1.date_input("Date", date.today())
            production_kg = col2.number_input("Total Production (KG)", min_value=0.0, format="%.2f")
            electricity_unit = col1.number_input("Electricity Consumed (kWh)", min_value=0.0, format="%.2f")
            breakdown_min = col2.number_input("Machine Breakdown (Minutes)", min_value=0, step=1)
            
            submitted = st.form_submit_button("Submit Data")
            
            if submitted:
                if production_kg > 0:
                    new_data = pd.DataFrame({
                        "Date": [entry_date],
                        "Production_KG": [production_kg],
                        "Electricity_Unit": [electricity_unit],
                        "Breakdown_Min": [breakdown_min]
                    })
                    new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
                    st.success("✅ Data successfully synced to the central server!")
                else:
                    st.error("⚠️ Error: Production (KG) must be greater than 0.")
    elif password != "":
        st.error("❌ Authentication Failed!")

# ---------------------------------------------------------
# লজিক ২: এমডি স্যারের প্যানেল
# ---------------------------------------------------------
elif user_role == "MD Sir":
    if password == "1234":
        st.success("✅ Secure Login Successful! Welcome Managing Director.")
        st.markdown("### ⚡ Electrical & Production Overview")
        
        df = pd.read_csv(DATA_FILE)
        
        if not df.empty:
            latest_data = df.iloc[-1] 
            prod = latest_data["Production_KG"]
            elec = latest_data["Electricity_Unit"]
            brk = latest_data["Breakdown_Min"]
            
            ukg_latest = elec / prod if prod > 0 else 0
            
            col1, col2, col3 = st.columns(3)
            col1.metric(label="Latest Power Consumption", value=f"{elec:,.2f} kWh")
            col2.metric(label="Current UKG Ratio", value=f"{ukg_latest:.2f}")
            col3.metric(label="Total Breakdown", value=f"{brk} Min")
            
            st.markdown("---")
            st.markdown("### 📈 Analytics & Trends")
            
            df['UKG'] = df['Electricity_Unit'] / df['Production_KG']
            
            chart_col1, chart_col2 = st.columns(2)
            with chart_col1:
                st.caption("Electricity Consumption (kWh)")
                st.bar_chart(df.set_index("Date")["Electricity_Unit"], color="#1D4ED8")
                
            with chart_col2:
                st.caption("UKG Efficiency Trend")
                st.line_chart(df.set_index("Date")["UKG"], color="#10B981")

            st.markdown("---")
            st.markdown("### 📊 Central Database Log")
            st.dataframe(df) # ওয়ার্নিং এড়ানোর জন্য use_container_width রিমুভ করা হয়েছে
            
        else:
            st.info("No data available in the server yet.")
            
    elif password != "":
        st.error("❌ Authentication Failed!")