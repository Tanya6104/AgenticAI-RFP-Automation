from main_agent import MainAgent
from datetime import datetime, timedelta

# -----------------------------
# 1. Dummy Data
# -----------------------------
today = datetime.today()

# RFPs
rfps = [
    {
        "RFP_ID": "RFP001",
        "Due_Date": (today + timedelta(days=30)).strftime("%Y-%m-%d"),  # 30 days from today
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
# 2. Initialize Main Agent
# -----------------------------
main_agent = MainAgent(rfps, oem_products, product_price, test_price)

# -----------------------------
# 3. Run Workflow
# -----------------------------
rfp_response = main_agent.process_rfp()

# -----------------------------
# 4. Display Results
# -----------------------------
if rfp_response:
    print("\n=== Final Consolidated RFP Response ===")
    for item in rfp_response:
        print(f"Product: {item['Product']}, Rank: {item['Rank']}, SKU: {item['Recommended_SKU']}, "
              f"Spec Match(%): {item['Spec_Match(%)']}, Material Price: {item['Material_Price']}, "
              f"Service Price: {item['Service_Price']}, Total Price: {item['Total_Price']}")
else:
    print("No RFP processed.")
