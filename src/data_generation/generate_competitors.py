import pandas as pd
import random
from datetime import datetime

products_df = pd.read_csv("data/raw/products.csv")

competitors = [
    "Amazon",
    "Flipkart",
    "Meesho",
    "Reliance Digital"
]

competitor_prices = []

for _, product in products_df.iterrows():

    our_price = product["current_price"]

    for competitor in competitors:

        variation = random.uniform(-0.20, 0.20)

        competitor_price = round(
            our_price * (1 + variation),
            2
        )

        competitor_prices.append({
            "product_id": product["product_id"],
            "competitor_name": competitor,
            "competitor_price": competitor_price,
            "captured_at": datetime.now()
        })

df = pd.DataFrame(competitor_prices)

df.to_csv(
    "data/raw/competitor_prices.csv",
    index=False
)

print("competitor_prices.csv generated successfully!")