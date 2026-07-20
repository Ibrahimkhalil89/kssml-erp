import streamlit as st
import pandas as pd
import os
from datetime import date

# ডাটা সেভ করার ফাইলের নাম
DATA_FILE = "daily_data.csv"

# ফাইল না থাকলে নতুন একটি ডাটাবেস তৈরি করা
if not os.path.exists(DATA_FILE):
    df = pd.DataFrame(columns=["Date", "Production_KG", "Electricity_Unit", "Breakdown_Min"])
    df.to_csv(DATA_FILE, index=False)

# পেজ সেটআপ
st.set_page_config(page_title="Khadiza Spinning Mills", layout="wide")

st.title("🏭 Khadiza Spinning Mills Limited")
st.markdown("### Central Monitoring Dashboard")

# সাইডবারে লগইন প্যানেল
st.sidebar.header("লগইন প্যানেল")
user_role = st.sidebar.selectbox("আপনার পদবি নির্বাচন করুন", ["MD Sir", "Floor In-charge"])
password = st.sidebar.text_input("পাসওয়ার্ড দিন", type="password")

# ---------------------------------------------------------
# লজিক ১: ফ্লোর ইনচার্জের প্যানেল
# ---------------------------------------------------------
if user_role == "Floor In-charge":
    if password == "5678":
        st.success("লগইন সফল! ডাটা এন্ট্রি প্যানেলে স্বাগতম।")
        st.header("📝 Daily Data Entry Form")
        
        with st.form("data_entry_form"):
            col1, col2 = st.columns(2)
            entry_date = col1.date_input("তারিখ", date.today())
            production_kg = col2.number_input("আজকের মোট উৎপাদন (KG)", min_value=0.0, format="%.2f")
            electricity_unit = col1.number_input("বিদ্যুৎ খরচ (kWh/Unit)", min_value=0.0, format="%.2f")
            breakdown_min = col2.number_input("ব্রেকডাউন টাইম (মিনিট)", min_value=0, step=1)
            
            submitted = st.form_submit_button("ডাটা সেভ করুন")
            
            if submitted:
                if production_kg > 0:
                    new_data = pd.DataFrame({
                        "Date": [entry_date],
                        "Production_KG": [production_kg],
                        "Electricity_Unit": [electricity_unit],
                        "Breakdown_Min": [breakdown_min]
                    })
                    new_data.to_csv(DATA_FILE, mode='a', header=False, index=False)
                    st.success("আজকের ডাটা সফলভাবে সার্ভারে সেভ হয়েছে!")
                else:
                    st.error("সতর্কতা: উৎপাদন (KG) ০-এর বেশি হতে হবে!")
    elif password != "":
        st.error("ভুল পাসওয়ার্ড!")

# ---------------------------------------------------------
# লজিক ২: এমডি স্যারের প্যানেল (গ্রাফ সহ)
# ---------------------------------------------------------
elif user_role == "MD Sir":
    if password == "1234":
        st.success("লগইন সফল হয়েছে! স্বাগতম MD Sir.")
        st.header("⚡ Electrical & Utility Department")
        
        df = pd.read_csv(DATA_FILE)
        
        if not df.empty:
            latest_data = df.iloc[-1] 
            prod = latest_data["Production_KG"]
            elec = latest_data["Electricity_Unit"]
            brk = latest_data["Breakdown_Min"]
            
            ukg_latest = elec / prod if prod > 0 else 0
            
            # ডাটা কার্ড
            col1, col2, col3 = st.columns(3)
            col1.metric(label="সর্বশেষ বিদ্যুৎ খরচ", value=f"{elec:,.2f} kWh")
            col2.metric(label="UKG (Unit Per KG)", value=f"{ukg_latest:.2f}")
            col3.metric(label="ব্রেকডাউন টাইম", value=f"{brk} মিনিট")
            
            st.markdown("---")
            st.subheader("📈 পারফরম্যান্স গ্রাফ (Performance Trends)")
            
            # গ্রাফের জন্য UKG হিসাব করা
            df['UKG'] = df['Electricity_Unit'] / df['Production_KG']
            
            # দুটি কলামে দুটি গ্রাফ দেখানো
            chart_col1, chart_col2 = st.columns(2)
            
            with chart_col1:
                st.markdown("**প্রতিদিনের বিদ্যুৎ খরচ (kWh)**")
                st.bar_chart(df.set_index("Date")["Electricity_Unit"], color="#f5b932")
                
            with chart_col2:
                st.markdown("**UKG (Unit per KG) ট্রেন্ড**")
                st.line_chart(df.set_index("Date")["UKG"], color="#ff2b2b")

            st.markdown("---")
            st.subheader("📊 বিগত দিনের ডাটা (History)")
            st.dataframe(df, use_container_width=True)
            
        else:
            st.info("এখনো কোনো ডাটা এন্ট্রি করা হয়নি।")
            
    elif password != "":
        st.error("ভুল পাসওয়ার্ড!")