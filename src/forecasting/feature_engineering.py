import pandas as pd

df = pd.read_csv(
    "data/processed/daily_demand.csv"
)

df["transaction_timestamp"] = pd.to_datetime(
    df["transaction_timestamp"]
)

df = df.sort_values(
    ["product_id", "transaction_timestamp"]
)

# 7-day lag
df["lag_7_demand"] = (
    df.groupby("product_id")["demand"]
    .shift(7)
)

# 30-day lag
df["lag_30_demand"] = (
    df.groupby("product_id")["demand"]
    .shift(30)
)

# 7-day rolling average
df["rolling_7_avg"] = (
    df.groupby("product_id")["demand"]
    .transform(
        lambda x: x.rolling(7).mean()
    )
)

# 30-day rolling average
df["rolling_30_avg"] = (
    df.groupby("product_id")["demand"]
    .transform(
        lambda x: x.rolling(30).mean()
    )
)

df.to_csv(
    "data/processed/daily_demand_features.csv",
    index=False
)

print("Feature engineering completed!")