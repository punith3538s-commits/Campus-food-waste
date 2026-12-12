import pandas as pd

# Read actual matching results
df = pd.read_csv("matching_report.csv")

# Calculate estimated delivery time
average_speed = 20

df["Estimated_Time_Min"] = (
    df["Distance_km"] / average_speed
) * 60

# Assign delivery priority
def get_priority(distance):

    if distance <= 2:
        return "High"

    elif distance <= 4:
        return "Medium"

    else:
        return "Low"


df["Delivery_Priority"] = df["Distance_km"].apply(get_priority)

# Set delivery status
df["Delivery_Status"] = "Pending"

# Sort deliveries by distance
df = df.sort_values(by="Distance_km")

print("\n========== SMART DELIVERY PLANNER ==========")

for _, row in df.iterrows():

    print("\nFood:", row["Food_Item"])
    print("Organisation:", row["Organisation"])
    print("Quantity:", row["Matched_Quantity"], "portions")
    print("Distance:", row["Distance_km"], "km")
    print("Estimated Time:", round(row["Estimated_Time_Min"]), "minutes")
    print("Priority:", row["Delivery_Priority"])
    print("Status:", row["Delivery_Status"])

# Save delivery report
df.to_csv("delivery_report.csv", index=False)

print("\nDelivery report generated successfully!")