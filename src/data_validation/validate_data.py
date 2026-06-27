import pandas as pd

files = [
    "products",
    "customers",
    "inventory",
    "competitor_prices",
    "transactions"
]

for file in files:

    df = pd.read_csv(f"data/raw/{file}.csv")

    print(f"\n===== {file} =====")

    print("\nMissing Values:")
    print(df.isnull().sum())

    print("\nDuplicate Rows:")
    print(df.duplicated().sum())


transactions = pd.read_csv("data/raw/transactions.csv")

transactions["expected_revenue"] = (
    transactions["quantity"]
    * transactions["selling_price"]
)
errors = transactions[
    abs(
        transactions["revenue"]
        - transactions["expected_revenue"]
    ) > 0.01
]


print("\nRevenue Errors:")
print(len(errors))