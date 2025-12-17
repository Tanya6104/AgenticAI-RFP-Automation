import streamlit as st
import pandas as pd
from main_agent import MainAgent
from datetime import datetime, timedelta

# -----------------------------
# Dummy Data
# -----------------------------
today = datetime.today()

# RFPs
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

# OEM Products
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

# Pricing Tables
product_price = {"MTR-101": 100, "MTR-102": 110, "MTR-103": 95,
                 "BAT-201": 50, "BAT-202": 45, "BAT-203": 48}

test_price = {"Vibration Test": 20, "Voltage Test": 10}

# -----------------------------
# Streamlit App
# -----------------------------
st.title("Agentic AI RFP Prototype Demo")

if st.button("Run Full Workflow"):
    # Initialize Main Agent
    main_agent = MainAgent(rfps, oem_products, product_price, test_price)
    response = main_agent.process_rfp()

    if response:
        # Convert to DataFrame
        df = pd.DataFrame(response)

        # -----------------------------
        # Selected RFP
        # -----------------------------
        selected_rfp = rfps[0]
        st.subheader("Selected RFP")
        st.write(f"RFP ID: {selected_rfp['RFP_ID']}")
        st.write(f"Due Date: {selected_rfp['Due_Date']}")

        # -----------------------------
        # Technical Recommendations
        # -----------------------------
        st.subheader("Technical Recommendations (Top 3 OEM Products)")
        df_recommend = df[["Product", "Rank", "Recommended_SKU", "Spec_Match(%)"]]
        st.dataframe(df_recommend)

        # -----------------------------
        # Pricing Table (Top 1 SKU)
        # -----------------------------
        st.subheader("Pricing Table (Top 1 SKU per Product)")
        df_price = df[df["Rank"] == 1][["Product", "Recommended_SKU", "Material_Price", "Service_Price", "Total_Price"]]
        st.dataframe(df_price)

        # -----------------------------
        # Final Consolidated RFP Response
        # -----------------------------
        st.subheader("Final Consolidated RFP Response")
        df_final = df[df["Rank"] == 1][["Product", "Recommended_SKU", "Spec_Match(%)",
                                        "Material_Price", "Service_Price", "Total_Price"]]
        st.dataframe(df_final)

        # -----------------------------
        # Charts
        # -----------------------------
        st.subheader("Spec Match % per Product (Top 1 SKU)")
        st.bar_chart(df_final.set_index("Product")["Spec_Match(%)"])

        st.subheader("Total Cost per Product (Top 1 SKU)")
        st.bar_chart(df_final.set_index("Product")["Total_Price"])

    else:
        st.write("No RFP processed.")
