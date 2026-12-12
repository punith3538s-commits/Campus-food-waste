
import pandas as pd
import random
from datetime import datetime, timedelta

# Food items and their popularity
food_items = {
    "Rice": 0.65,
    "Chapati": 0.55,
    "Dal": 0.45,
    "Sambar": 0.50,
    "Vegetable Curry": 0.35,
    "Curd Rice": 0.30,
    "Idli": 0.60,
    "Dosa": 0.55,
    "Poori": 0.40,
    "Upma": 0.30
}

weather_conditions = ["Sunny", "Cloudy", "Rainy"]

records = []

start_date = datetime(2026, 11, 1)

# Generate 30 days of data
for day in range(30):

    date = start_date + timedelta(days=day)

    weekday = date.strftime("%A")

    # Student attendance
    if weekday in ["Saturday", "Sunday"]:
        students = random.randint(30, 100)
    else:
        students = random.randint(250, 500)

    weather = random.choice(weather_conditions)

    event = random.choice(["Yes", "No"])

    # Generate records for every food
    for food, popularity in food_items.items():

        demand = int(students * popularity)

        # Adjust demand based on weather
        if weather == "Rainy":
            demand = int(demand * 0.90)

        # College event increases demand
        if event == "Yes":
            demand = int(demand * 1.15)

        # Add small random variation
        demand = int(demand * random.uniform(0.90, 1.10))

        prepared = int(demand * random.uniform(1.05, 1.25))

        sold = min(
            prepared,
            int(demand * random.uniform(0.95, 1.02))
        )

        leftover = prepared - sold

        records.append({
            "Date": date.strftime("%Y-%m-%d"),
            "Day": weekday,
            "Food_Item": food,
            "Student_Count": students,
            "Weather": weather,
            "Event": event,
            "Prepared": prepared,
            "Sold": sold,
            "Leftover": leftover
        })

# Create DataFrame
df = pd.DataFrame(records)

# Save improved dataset
df.to_csv("improved_food_waste_dataset.csv", index=False)

print("Improved dataset created successfully!")
print("Total records:", len(df))

print("\nFirst 10 records:")
print(df.head(10))

print("\nDataset information:")
print(df.info())

print("\nTotal leftover by food:")
print(df.groupby("Food_Item")["Leftover"].sum())
