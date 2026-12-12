import pandas as pd
from pathlib import Path

# File paths
food_file = Path("surplus_food.csv")
org_file = Path("organisations.csv")

# Read data
food_df = pd.read_csv(food_file)
org_df = pd.read_csv(org_file)

# Clean data
food_df["Food_Item"] = food_df["Food_Item"].str.strip()
org_df["Food_Item"] = org_df["Food_Item"].str.strip()

food_df["Quantity"] = pd.to_numeric(
    food_df["Quantity"], errors="coerce"
).fillna(0)

org_df["Required"] = pd.to_numeric(
    org_df["Required"], errors="coerce"
).fillna(0)

# Create working copies
remaining_food = food_df.copy()
remaining_orgs = org_df.copy()

matching_results = []

print("\n========== NGO FOOD MATCHING SYSTEM ==========")

# Match surplus food with organisations
for food_index, food in remaining_food.iterrows():

    item = food["Food_Item"]
    available = int(food["Quantity"])

    matching_orgs = remaining_orgs[
        (remaining_orgs["Food_Item"].str.lower() == item.lower()) &
        (remaining_orgs["Required"] > 0)
    ].sort_values(
        by=["Priority", "Distance_km"]
    )

    for org_index, org in matching_orgs.iterrows():

        if available <= 0:
            break

        required = int(org["Required"])

        matched = min(available, required)

        if matched > 0:

            matching_results.append({
                "Food_Item": item,
                "Organisation": org["Organisation"],
                "Matched_Quantity": matched,
                "Distance_km": org["Distance_km"],
                "Priority": org["Priority"]
            })

            print(
                item, "->", org["Organisation"],
                "| Quantity:", matched
            )

            available -= matched

            remaining_orgs.loc[
                org_index, "Required"
            ] -= matched

    remaining_food.loc[
        food_index, "Quantity"
    ] = available


# Create matching report
columns = [
    "Food_Item",
    "Organisation",
    "Matched_Quantity",
    "Distance_km",
    "Priority"
]

matching_df = pd.DataFrame(
    matching_results,
    columns=columns
)

matching_df.to_csv("matching_report.csv", index=False)


# Save remaining surplus separately
remaining_food = remaining_food[
    remaining_food["Quantity"] > 0
]

remaining_food.to_csv(
    "remaining_surplus_report.csv",
    index=False
)


# Display results
print("\n========== MATCHING COMPLETED ==========")

print("\nMatching Report:")
print(matching_df)

print(
    "\nTotal Food Matched:",
    int(matching_df["Matched_Quantity"].sum()),
    "portions"
)

print(
    "\nRemaining Surplus:",
    int(remaining_food["Quantity"].sum()),
    "portions"
)

print("\nMatching report saved successfully!")
print("Original CSV files were not changed.")