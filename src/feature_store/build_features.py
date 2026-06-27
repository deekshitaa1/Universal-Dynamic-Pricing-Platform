import pandas as pd

transactions = pd.read_csv("data/raw/transactions.csv")
products = pd.read_csv("data/raw/products.csv")
customers = pd.read_csv("data/raw/customers.csv")
inventory = pd.read_csv("data/raw/inventory.csv")
competitors = pd.read_csv("data/raw/competitor_prices.csv")
product_features = (
    transactions
    .groupby("product_id")
    .agg(
        avg_quantity_sold=("quantity","mean"),
        avg_revenue=("revenue","mean"),
        transaction_count=("transaction_id","count")
    )
    .reset_index()
)
customer_features = (
    transactions
    .groupby("customer_id")
    .agg(
        total_spend=("revenue","sum"),
        total_orders=("transaction_id","count")
    )
    .reset_index()
)

customer_features["avg_order_value"] = (
    customer_features["total_spend"]
    / customer_features["total_orders"]
)

competitor_features = (
    competitors
    .groupby("product_id")
    .agg(
        avg_competitor_price=("competitor_price","mean"),
        min_competitor_price=("competitor_price","min"),
        max_competitor_price=("competitor_price","max")
    )
    .reset_index()
)

product_features = (
    product_features
    .merge(
        products[
            [
                "product_id",
                "cost_price",
                "current_price"
            ]
        ],
        on="product_id"
    )
)

product_features["price_to_cost_ratio"] = (
    product_features["current_price"]
    / product_features["cost_price"]
)

product_features = (
    product_features
    .merge(
        inventory[
            [
                "product_id",
                "stock_level"
            ]
        ],
        on="product_id"
    )
)

product_features = (
    product_features
    .merge(
        competitor_features,
        on="product_id"
    )
)
product_features.to_csv(
    "data/processed/product_features.csv",
    index=False
)

customer_features.to_csv(
    "data/processed/customer_features.csv",
    index=False
)

print("Feature Store Created Successfully!")