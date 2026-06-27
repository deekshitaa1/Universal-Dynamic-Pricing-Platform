import pandas as pd
import random
from datetime import datetime

products_df = pd.read_csv("data/raw/products.csv")
customers_df = pd.read_csv("data/raw/customers.csv")
calendar_df = pd.read_csv("data/raw/calendar_features.csv")

base_demand = {
    "Electronics": 5,
    "Fashion": 12,
    "Home": 8,
    "Beauty": 15,
    "Sports": 10,
    "Books": 7,
    "Toys": 6,
    "Groceries": 25,
    "Automotive": 4,
    "Healthcare": 18
}

transactions = []
transaction_id = 1

for _ in range(50000):

    customer = customers_df.sample(1).iloc[0]

    product = products_df.sample(1).iloc[0]

    category = product["category"]

    demand_score = base_demand.get(category, 5)

    loyalty = customer["loyalty_tier"]

    if loyalty == "Gold":
        demand_score *= 1.2

    elif loyalty == "Platinum":
        demand_score *= 1.5

    quantity = max(
        1,
        int(random.gauss(demand_score, 2))
    )

    selling_price = product["current_price"]

    revenue = round(
        quantity * selling_price,
        2
    )

    random_date = calendar_df.sample(1).iloc[0]

    transactions.append({
        "transaction_id": transaction_id,
        "customer_id": customer["customer_id"],
        "product_id": product["product_id"],
        "quantity": quantity,
        "selling_price": selling_price,
        "revenue": revenue,
        "transaction_timestamp": random_date["date"]
    })

    transaction_id += 1
df = pd.DataFrame(transactions)

df.to_csv(
    "data/raw/transactions.csv",
    index=False
)

print("transactions.csv generated successfully!")
