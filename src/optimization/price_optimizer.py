import pandas as pd

products = pd.read_csv(
    "data/raw/products.csv"
)

elasticity = pd.read_csv(
    "data/processed/elasticity_by_category.csv"
)

results = []

for _, product in products.iterrows():

    product_id = product["product_id"]
    category = product["category"]
    current_price = product["current_price"]

    row = elasticity[
        elasticity["category"] == category
    ]

    if len(row) == 0:
        continue

    coefficient = row[
        "price_coefficient"
    ].values[0]

    best_price = current_price
    best_revenue = 0

    for multiplier in [0.8, 0.9, 1.0, 1.1, 1.2]:

        test_price = current_price * multiplier

        predicted_demand = (
            100
            + coefficient * test_price
        )

        predicted_demand = max(
            predicted_demand,
            1
        )

        revenue = (
            predicted_demand
            * test_price
        )

        if revenue > best_revenue:

            best_revenue = revenue
            best_price = test_price

    results.append({
        "product_id": product_id,
        "category": category,
        "current_price": current_price,
        "recommended_price": round(best_price, 2),
        "expected_revenue": round(best_revenue, 2)
    })

optimized = pd.DataFrame(results)

optimized.to_csv(
    "data/processed/optimized_prices_v2.csv",
    index=False
)

print(optimized.head())

print("\nOptimization V2 Completed!")