import pandas as pd
import random
from datetime import datetime

products_df = pd.read_csv("data/raw/products.csv")

inventory = []

for _, product in products_df.iterrows():

    category = product["category"]

    if category == "Electronics":
        stock_level = random.randint(50, 500)

    elif category == "Fashion":
        stock_level = random.randint(100, 1000)

    elif category == "Groceries":
        stock_level = random.randint(1000, 5000)

    elif category == "Books":
        stock_level = random.randint(200, 2000)

    else:
        stock_level = random.randint(100, 1500)

    inventory.append({
        "inventory_id": product["product_id"],
        "product_id": product["product_id"],
        "stock_level": stock_level,
        "warehouse": random.choice([
            "Bangalore",
            "Mumbai",
            "Delhi",
            "Hyderabad"
        ]),
        "updated_at": datetime.now()
    })
df = pd.DataFrame(inventory)

df.to_csv("data/raw/inventory.csv", index=False)

print("inventory.csv generated successfully!")