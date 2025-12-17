from agents import SalesAgent, TechnicalAgent, PricingAgent
from spec_match import spec_match
from datetime import datetime, timedelta

# -----------------------------
# Dummy Data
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
# Main Agent (Orchestrator)
# -----------------------------
class MainAgent:
    def __init__(self, rfps, oem_products, product_price, test_price):
        # Initialize worker agents
        self.sales_agent = SalesAgent(rfps)
        self.technical_agent = TechnicalAgent(oem_products)
        self.pricing_agent = PricingAgent(product_price, test_price)

    def process_rfp(self):
        # Step 1: Sales Agent selects RFP
        selected_rfp = self.sales_agent.select_rfp()
        if not selected_rfp:
            print("Main Agent: No RFP selected. Workflow ended.")
            return None

        # Step 2: Technical Agent recommends products
        technical_recommendations = self.technical_agent.recommend_products(selected_rfp)

        # Step 3: Pricing Agent calculates prices
        price_table = self.pricing_agent.calculate_price(technical_recommendations, selected_rfp)

        # Step 4: Consolidate final response
        final_response = []
        for product, top3_list in technical_recommendations.items():
            for rank, (oem, match_percent) in enumerate(top3_list, start=1):
                # Include SKU, spec match, prices
                price_info = price_table[product] if rank == 1 else {"Material_Price": None, "Service_Price": None, "Total_Price": None}

                final_response.append({
                    "Product": product,
                    "Rank": rank,
                    "Recommended_SKU": oem["SKU"],
                    "Spec_Match(%)": match_percent,
                    "Material_Price": price_info["Material_Price"],
                    "Service_Price": price_info["Service_Price"],
                    "Total_Price": price_info["Total_Price"]
                })

        return final_response


# -----------------------------
# Run Main Agent Workflow
# -----------------------------
if __name__ == "__main__":
    main_agent = MainAgent(rfps, oem_products, product_price, test_price)
    consolidated_response = main_agent.process_rfp()

    if consolidated_response:
        print("\n--- Final RFP Response ---")
        for item in consolidated_response:
            print(item)
