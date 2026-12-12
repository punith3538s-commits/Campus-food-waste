
import pandas as pd
import random
from datetime import datetime, timedelta

# Food items
food_items = [
    "Rice",
    "Chapati",
    "Dal",
    "Sambar",
    "Vegetable Curry",
    "Curd Rice",
    "Idli",
    "Dosa",
    "Poori",
    "Upma"
]

records = []

# Generate 30 days of data
start_date = datetime(2026, 11, 1)

for day in range(30):
    date = start_date + timedelta(days=day)

    for food in food_items:

        prepared = random.randint(50, 150)
        sold = random.randint(30, prepared)
        leftover = prepared - sold

        records.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Food_Item": food,
            "Prepared": prepared,
            "Sold": sold,
            "Leftover": leftover
        })

# Create dataset
df = pd.DataFrame(records)

# Save dataset
df.to_csv("food_waste_dataset.csv", index=False)

print("Dataset created successfully!")
print("Total records:", len(df))
print(df.head())
