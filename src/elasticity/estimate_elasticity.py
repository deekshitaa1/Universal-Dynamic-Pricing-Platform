import pandas as pd
from sklearn.linear_model import LinearRegression

transactions = pd.read_csv(
    "data/raw/transactions.csv"
)

products = pd.read_csv(
    "data/raw/products.csv"
)

df = transactions.merge(
    products[
        [
            "product_id",
            "category"
        ]
    ],
    on="product_id"
)

results = []

for category in df["category"].unique():

    category_df = df[
        df["category"] == category
    ]

    X = category_df[
        ["selling_price"]
    ]

    y = category_df[
        "quantity"
    ]

    if len(category_df) < 50:
        continue

    model = LinearRegression()

    model.fit(X, y)

    coefficient = model.coef_[0]

    results.append({
        "category": category,
        "price_coefficient": coefficient
    })

elasticity_df = pd.DataFrame(results)

print(elasticity_df)

elasticity_df.to_csv(
    "data/processed/elasticity_by_category.csv",
    index=False
)

print("Elasticity V2 Completed!")