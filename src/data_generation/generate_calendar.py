import pandas as pd
from datetime import datetime

dates = pd.date_range(
    start="2023-01-01",
    end="2025-12-31"
)

calendar_data = []

for date in dates:

    month = date.month

    festival_flag = False

    # Simulated festivals
    if month in [10, 11]:
        festival_flag = True

    holiday_flag = date.weekday() >= 5

    calendar_data.append({
        "date": date.date(),
        "day_of_week": date.day_name(),
        "weekend_flag": holiday_flag,
        "holiday_flag": holiday_flag,
        "festival_flag": festival_flag
    })

df = pd.DataFrame(calendar_data)

df.to_csv(
    "data/raw/calendar_features.csv",
    index=False
)

print("calendar_features.csv generated successfully!")