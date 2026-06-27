import pandas as pd

products = pd.read_csv(
    "data/raw/products.csv"
)

inventory = pd.read_csv(
    "data/raw/inventory.csv"
)

competitors = pd.read_csv(
    "data/raw/competitor_prices.csv"
)

optimized = pd.read_csv(
    "data/processed/optimized_prices_v2.csv"
)

product_id = int(
    input("Enter Product ID: ")
)

product = products[
    products["product_id"] == product_id
]

if len(product) == 0:
    print("Product not found!")
    exit()

inventory_row = inventory[
    inventory["product_id"] == product_id
]

competitor_row = competitors[
    competitors["product_id"] == product_id
]

optimized_row = optimized[
    optimized["product_id"] == product_id
]

print("\n===== PRICE RECOMMENDATION =====")

print(
    "Product ID:",
    product_id
)

print(
    "Category:",
    product.iloc[0]["category"]
)

print(
    "Current Price:",
    product.iloc[0]["current_price"]
)

print(
    "Recommended Price:",
    optimized_row.iloc[0]["recommended_price"]
)

print(
    "Inventory:",
    inventory_row.iloc[0]["stock_level"]
)

print(
    "Competitor Price:",
    competitor_row.iloc[0]["competitor_price"]
)

print(
    "Expected Revenue:",
    optimized_row.iloc[0]["expected_revenue"]
)