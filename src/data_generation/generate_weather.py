import pandas as pd
import random

cities = [
    "Bangalore",
    "Mumbai",
    "Delhi",
    "Hyderabad",
    "Chennai",
    "Pune",
    "Kolkata"
]

dates = pd.date_range(
    start="2023-01-01",
    end="2025-12-31"
)

weather_data = []

for city in cities:

    for date in dates:

        weather_data.append({
            "city": city,
            "date": date.date(),
            "temperature": round(
                random.uniform(15, 40), 1
            ),
            "rainfall": round(
                random.uniform(0, 200), 1
            ),
            "weather_condition": random.choice([
                "Sunny",
                "Cloudy",
                "Rainy"
            ])
        })

df = pd.DataFrame(weather_data)

df.to_csv(
    "data/raw/weather.csv",
    index=False
)

print("weather.csv generated successfully!")