import pandas as pd

# Read delivery report
df = pd.read_csv("delivery_report.csv")

# Calculate total food matched
total_matched = df["Matched_Quantity"].sum()

# Calculate food delivered
delivered = df.loc[
    df["Delivery_Status"] == "Delivered",
    "Matched_Quantity"
].sum()

# Calculate accepted food
accepted = df.loc[
    df["Delivery_Status"] == "Accepted",
    "Matched_Quantity"
].sum()

# Calculate pending food
pending = df.loc[
    df["Delivery_Status"] == "Pending",
    "Matched_Quantity"
].sum()

# Calculate delivery completion percentage
if total_matched > 0:
    completion = (delivered / total_matched) * 100
else:
    completion = 0

# Display results
print("\n========== IMPACT & SUSTAINABILITY ANALYTICS ==========")

print("Total Food Matched:", total_matched, "portions")
print("Food Delivered:", delivered, "portions")
print("Food Accepted:", accepted, "portions")
print("Food Pending:", pending, "portions")

print("\nDelivery Completion:", round(completion, 2), "%")

print("\n=======================================================")