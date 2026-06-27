from fastapi import FastAPI
import pandas as pd

app = FastAPI(
    title="Dynamic Pricing Platform"
)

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


@app.get("/")
def home():

    return {
        "message": "Dynamic Pricing Platform Running"
    }


@app.get("/recommend-price/{product_id}")
def recommend_price(product_id: int):

    product = products[
        products["product_id"] == product_id
    ]

    if len(product) == 0:

        return {
            "error": "Product not found"
        }

    inventory_row = inventory[
        inventory["product_id"] == product_id
    ]

    competitor_row = competitors[
        competitors["product_id"] == product_id
    ]

    optimized_row = optimized[
        optimized["product_id"] == product_id
    ]

    return {
        "product_id": int(product_id),
        "category": str(
            product.iloc[0]["category"]
        ),
        "current_price": float(
            product.iloc[0]["current_price"]
        ),
        "recommended_price": float(
            optimized_row.iloc[0]["recommended_price"]
        ),
        "inventory": int(
            inventory_row.iloc[0]["stock_level"]
        ),
        "competitor_price": float(
            competitor_row.iloc[0]["competitor_price"]
        ),
        "expected_revenue": float(
            optimized_row.iloc[0]["expected_revenue"]
        )
    }