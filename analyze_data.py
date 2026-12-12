import pandas as pd
import matplotlib.pyplot as plt

# Load our dataset
df = pd.read_csv("food_waste_dataset.csv")

# Calculate total leftover food for each item
waste = df.groupby("Food_Item")["Leftover"].sum()

# Display the results
print("FOOD WASTE ANALYSIS")
print("===================")

print(waste)

# Find food with highest waste
highest_waste = waste.idxmax()

print("\nFood with highest waste:", highest_waste)

# Create bar graph
waste.plot(kind="bar")

plt.title("Food Waste Analysis")
plt.xlabel("Food Items")
plt.ylabel("Total Leftover Quantity")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()