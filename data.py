import pandas as pd

# -----------------------------
# 1. Dummy RFPs
# -----------------------------
rfps = [
    {
        "RFP_ID": "RFP001",
        "Due_Date": "2025-03-15",
        "Scope_of_Supply": [
            {"Product": "Motor", "Specs": {"Power": 5, "Voltage": 220}},
            {"Product": "Battery", "Specs": {"Capacity": 200, "Voltage": 12}}
        ],
        "Tests": ["Vibration Test", "Voltage Test"]
    },
    {
        "RFP_ID": "RFP002",
        "Due_Date": "2025-04-10",
        "Scope_of_Supply": [
            {"Product": "Sensor", "Specs": {"Range": 50, "Accuracy": 0.5}}
        ],
        "Tests": ["Calibration Test"]
    }
]

# Optionally, save RFPs to CSV
rfp_rows = []
for rfp in rfps:
    for item in rfp["Scope_of_Supply"]:
        row = {
            "RFP_ID": rfp["RFP_ID"],
            "Due_Date": rfp["Due_Date"],
            "Product": item["Product"],
            "Specs": str(item["Specs"]),
            "Tests": ", ".join(rfp["Tests"])
        }
        rfp_rows.append(row)

rfps_df = pd.DataFrame(rfp_rows)
rfps_df.to_csv("rfps.csv", index=False)
print("rfps.csv created")

# -----------------------------
# 2. Dummy OEM Products
# -----------------------------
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
    ],
    "Sensor": [
        {"SKU": "SNS-301", "Specs": {"Range": 50, "Accuracy": 0.5}},
        {"SKU": "SNS-302", "Specs": {"Range": 45, "Accuracy": 0.5}},
        {"SKU": "SNS-303", "Specs": {"Range": 50, "Accuracy": 0.6}}
    ]
}

# Save OEM products to CSV
oem_rows = []
for product, items in oem_products.items():
    for item in items:
        oem_rows.append({
            "Product": product,
            "SKU": item["SKU"],
            "Specs": str(item["Specs"])
        })

oem_df = pd.DataFrame(oem_rows)
oem_df.to_csv("oem_products.csv", index=False)
print("oem_products.csv created")

# -----------------------------
# 3. Dummy Pricing
# -----------------------------
product_price = {
    "MTR-101": 100, "MTR-102": 110, "MTR-103": 95,
    "BAT-201": 50, "BAT-202": 45, "BAT-203": 48,
    "SNS-301": 70, "SNS-302": 65, "SNS-303": 68
}

pricing_df = pd.DataFrame(list(product_price.items()), columns=["SKU", "Material_Price"])
pricing_df.to_csv("pricing.csv", index=False)
print("pricing.csv created")

# -----------------------------
# 4. Dummy Test Prices
# -----------------------------
test_price = {
    "Vibration Test": 20,
    "Voltage Test": 10,
    "Calibration Test": 15
}

test_df = pd.DataFrame(list(test_price.items()), columns=["Test", "Service_Price"])
test_df.to_csv("tests.csv", index=False)
print("tests.csv created")
