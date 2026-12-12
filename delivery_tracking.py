import pandas as pd

# Read delivery report
df = pd.read_csv("delivery_report.csv")

print("\n========== DELIVERY TRACKING ==========")

for index, row in df.iterrows():

    print("\nDelivery:", index + 1)
    print("Organisation:", row["Organisation"])
    print("Food:", row["Food_Item"])
    print("Quantity:", row["Matched_Quantity"])

    print("\n1. Accepted")
    print("2. Picked Up")
    print("3. Delivered")
    print("4. Pending")

    choice = input("Enter delivery status (1-4): ")

    if choice == "1":
        status = "Accepted"

    elif choice == "2":
        status = "Picked Up"

    elif choice == "3":
        status = "Delivered"

    else:
        status = "Pending"

    df.loc[index, "Delivery_Status"] = status

# Save updated delivery status
df.to_csv("delivery_report.csv", index=False)

print("\n========== UPDATED DELIVERY REPORT ==========")

print(df[["Organisation", "Food_Item", "Delivery_Status"]])

print("\nDelivery tracking updated successfully!")