import pandas as pd
import random
from datetime import datetime, timedelta

cities = [
    "Bangalore",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Kolkata",
    "Ahmedabad"
]

loyalty_tiers = [
    "Bronze",
    "Silver",
    "Gold",
    "Platinum"
]

customers = []

for i in range(1, 100001):

    signup_date = (
        datetime.now() -
        timedelta(days=random.randint(1, 2000))
    ).date()

    customers.append({
        "customer_id": i,
        "city": random.choice(cities),
        "age_group": random.choice([
            "18-25",
            "26-35",
            "36-45",
            "46-60",
            "60+"
        ]),
        "loyalty_tier": random.choice(loyalty_tiers),
        "signup_date": signup_date
    })

df = pd.DataFrame(customers)

df.to_csv("data/raw/customers.csv", index=False)

print("customers.csv generated successfully!")