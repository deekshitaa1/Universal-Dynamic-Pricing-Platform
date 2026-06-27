import pandas as pd

transactions = pd.read_csv(
    "data/raw/transactions.csv"
)

transactions["transaction_timestamp"] = pd.to_datetime(
    transactions["transaction_timestamp"]
)

daily_demand = (
    transactions
    .groupby(
        [
            "transaction_timestamp",
            "product_id"
        ]
    )
    .agg(
        demand=("quantity", "sum"),
        revenue=("revenue", "sum")
    )
    .reset_index()
)

daily_demand.to_csv(
    "data/processed/daily_demand.csv",
    index=False
)

print("daily_demand.csv created!")