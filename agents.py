from datetime import datetime, timedelta
from spec_match import spec_match  # Make sure spec_match.py is in the same folder

# -----------------------------
# 1. Sales Agent
# -----------------------------
class SalesAgent:
    def __init__(self, rfps):
        self.rfps = rfps

    def select_rfp(self):
        """
        Select RFPs due in the next 3 months and return the first one.
        """
        today = datetime.today()
        three_months_later = today + timedelta(days=90)
        upcoming_rfps = []

        for rfp in self.rfps:
            due_date = datetime.strptime(rfp["Due_Date"], "%Y-%m-%d")
            if today <= due_date <= three_months_later:
                upcoming_rfps.append(rfp)

        if not upcoming_rfps:
            print("Sales Agent: No RFPs due in the next 3 months.")
            return None

        selected_rfp = upcoming_rfps[0]  # For prototype, select the first
        print(f"Sales Agent: Selected RFP {selected_rfp['RFP_ID']} due {selected_rfp['Due_Date']}")
        return selected_rfp

# -----------------------------
# 2. Technical Agent
# -----------------------------
class TechnicalAgent:
    def __init__(self, oem_products):
        self.oem_products = oem_products

    def recommend_products(self, rfp):
        """
        Recommend top 3 OEM products for each product in the RFP based on spec match.
        Returns a recommendation table.
        """
        recommendations = {}

        for item in rfp["Scope_of_Supply"]:
            product_name = item["Product"]
            rfp_specs = item["Specs"]
            oem_list = self.oem_products.get(product_name, [])

            # Calculate spec match for each OEM product
            scored = [(oem, spec_match(rfp_specs, oem["Specs"])) for oem in oem_list]

            # Sort top 3 matches
            top3 = sorted(scored, key=lambda x: x[1], reverse=True)[:3]
            recommendations[product_name] = top3

        print("Technical Agent: Product recommendations generated.")
        return recommendations

# -----------------------------
# 3. Pricing Agent
# -----------------------------
class PricingAgent:
    def __init__(self, product_price, test_price):
        self.product_price = product_price
        self.test_price = test_price

    def calculate_price(self, recommendations, rfp):
        """
        Calculate material and service prices for recommended products.
        Returns consolidated price table.
        """
        price_table = {}

        for product, top3 in recommendations.items():
            top_sku = top3[0][0]["SKU"]  # Select top OEM product
            material_price = self.product_price.get(top_sku, 0)
            service_price = sum([self.test_price.get(test, 0) for test in rfp["Tests"]])
            total_price = material_price + service_price

            price_table[product] = {
                "SKU": top_sku,
                "Material_Price": material_price,
                "Service_Price": service_price,
                "Total_Price": total_price
            }

        print("Pricing Agent: Price table calculated.")
        return price_table


# -----------------------------
# Example Usage
# -----------------------------
if __name__ == "__main__":
    # -----------------------------
    # Dummy Data
    # -----------------------------
    today = datetime.today()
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
    # Initialize Agents
    # -----------------------------
    sales_agent = SalesAgent(rfps)
    technical_agent = TechnicalAgent(oem_products)
    pricing_agent = PricingAgent(product_price, test_price)

    # -----------------------------
    # Run Workflow
    # -----------------------------
    selected_rfp = sales_agent.select_rfp()
    if selected_rfp:
        recommendations = technical_agent.recommend_products(selected_rfp)
        price_table = pricing_agent.calculate_price(recommendations, selected_rfp)

        print("\nFinal Price Table:")
        for prod, data in price_table.items():
            print(prod, data)
    else:
        print("No RFP selected. Workflow ended.")
