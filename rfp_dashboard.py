# File: rfp_dashboard.py
import streamlit as st
import pandas as pd
from main_agent import MainAgent
from datetime import datetime, timedelta

# -----------------------------
# Dummy Data
# -----------------------------
today = datetime.today()

rfps = [
    {
        "RFP_ID": "RFP001",
        "Due_Date": (today + timedelta(days=30)).strftime("%Y-%m-%d"),
        "Scope_of_Supply": [
            {"Product": "Motor", "Specs": {"Power": 5, "Voltage": 220}},
            {"Product": "Battery", "Specs": {"Capacity": 200, "Voltage": 12}}
        ],
        "Tests": ["Vibration Test", "Voltage Test"]
    }
]

oem_products = {
    "Motor": [
        {"SKU": "MTR-101", "Specs": {"Power": 5, "Voltage": 220}},
        {"SKU": "MTR-102", "Specs": {"Power": 6, "Voltage": 220}},
        {"SKU": "MTR-103", "Specs": {"Power": 5, "Voltage": 210}}
    ],
    "Battery": [
        {"SKU": "BAT-201", "Specs": {"Capacity": 200, "Voltage": 12}},
        {"SKU": "BAT-202", "Specs": {"Capacity": 180, "Voltage": 12}},
        {"SKU": "BAT-203", "Specs": {"Capacity": 200, "Voltage": 11}}
    ]
}

product_price = {"MTR-101": 100, "MTR-102": 110, "MTR-103": 95,
                 "BAT-201": 50, "BAT-202": 45, "BAT-203": 48}

test_price = {"Vibration Test": 20, "Voltage Test": 10}

# -----------------------------
# Streamlit App
# -----------------------------
st.title("Agentic AI RFP Workflow Demo")

if st.button("Run Workflow"):
    main_agent = MainAgent(rfps, oem_products, product_price, test_price)
    response = main_agent.process_rfp()
    
    if response:
        df = pd.DataFrame(response)
        st.dataframe(df)
    else:
        st.write("No RFP processed.")
