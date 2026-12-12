import pandas as pd
from pathlib import Path

# File paths
surplus_file = Path("surplus_food.csv")
report_file = Path("surplus_food_report.csv")


# Check whether surplus file exists
if surplus_file.exists():

    df = pd.read_csv(surplus_file)

else:

    df = pd.DataFrame(columns=["Food_Item", "Quantity"])


# Check required columns
required_columns = ["Food_Item", "Quantity"]

if not all(column in df.columns for column in required_columns):

    raise ValueError("surplus_food.csv must contain Food_Item and Quantity columns.")


# Convert quantity into numbers
df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
).fillna(0)


# Combine quantities of the same food
df = df.groupby("Food_Item", as_index=False)["Quantity"].sum()


# Remove foods with zero or negative surplus
surplus = df[df["Quantity"] > 0].copy()


# Display report
print("\n========== FOOD SURPLUS REPORT ==========")

print(surplus)


# Calculate total surplus
total_surplus = int(surplus["Quantity"].sum())

print("\n========== AVAILABLE SURPLUS FOOD ==========")

for _, row in surplus.iterrows():

    print(
        row["Food_Item"],
        ":",
        int(row["Quantity"]),
        "portions"
    )


print("\nTotal Available Surplus:", total_surplus, "portions")


# Save report
surplus.to_csv(report_file, index=False)

print("\nSurplus report created successfully!")