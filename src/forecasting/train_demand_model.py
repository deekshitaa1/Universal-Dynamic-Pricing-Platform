import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load engineered dataset
df = pd.read_csv(
    "data/processed/daily_demand_features.csv"
)

# Convert date column
df["transaction_timestamp"] = pd.to_datetime(
    df["transaction_timestamp"]
)

# Create date features
df["day"] = df["transaction_timestamp"].dt.day
df["month"] = df["transaction_timestamp"].dt.month
df["year"] = df["transaction_timestamp"].dt.year
df["dayofweek"] = df["transaction_timestamp"].dt.dayofweek

# Remove rows with missing lag values
df["lag_7_demand"] = df["lag_7_demand"].fillna(0)
df["rolling_7_avg"] = df["rolling_7_avg"].fillna(0)

print("Dataset Shape:", df.shape)

# Features
features = [
    "product_id",
    "day",
    "month",
    "year",
    "dayofweek",
    "lag_7_demand",
    
    "rolling_7_avg"
]

X = df[features]
y = df["demand"]

# Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

# Train
model.fit(X_train, y_train)

# Predict
preds = model.predict(X_test)

# Metrics
mae = mean_absolute_error(y_test, preds)
r2 = r2_score(y_test, preds)

print(f"MAE: {mae:.4f}")
print(f"R2 Score: {r2:.4f}")

# Save Model
joblib.dump(
    model,
    "models/demand_forecasting_model_v2.pkl"
)

print("Demand Forecasting V2 Model Saved!")