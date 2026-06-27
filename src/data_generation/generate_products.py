import pandas as pd
import random
from datetime import datetime, timedelta

categories = [
    "Electronics",
    "Fashion",
    "Home",
    "Beauty",
    "Sports",
    "Books",
    "Toys",
    "Groceries",
    "Automotive",
    "Healthcare"
]

products = []

for i in range(1, 10001):
    category = random.choice(categories)

    cost_price = round(random.uniform(100, 5000), 2)

    markup = random.uniform(1.2, 2.5)

    current_price = round(cost_price * markup, 2)

    launch_date = (
        datetime.now() -
        timedelta(days=random.randint(1, 1000))
    ).date()

    products.append({
        "product_id": i,
        "product_name": f"Product_{i}",
        "category": category,
        "brand": f"Brand_{random.randint(1,100)}",
        "cost_price": cost_price,
        "current_price": current_price,
        "launch_date": launch_date,
        "active_flag": True
    })

df = pd.DataFrame(products)

df.to_csv("data/raw/products.csv", index=False)

print("products.csv generated successfully!")