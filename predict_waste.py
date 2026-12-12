import joblib
import pandas as pd

# Load trained AI model
model = joblib.load("food_demand_model.pkl")

print("================================")
print(" CAMPUS FOOD WASTE PREDICTION")
print("================================")

# Get information
day = input("Enter day: ")

food = input("Enter food item: ")

students = int(input("Enter student count: "))

weather = input("Enter weather (Sunny, Cloudy, Rainy): ")

event = input("College event? (Yes/No): ")

prepared = int(input("How much food is prepared? "))

# Prepare input
data = pd.DataFrame([{
    "Day": day,
    "Food_Item": food,
    "Student_Count": students,
    "Weather": weather,
    "Event": event
}])

# Predict demand
predicted_demand = model.predict(data)[0]

# Calculate expected leftover
predicted_waste = max(0, prepared - predicted_demand)

# Display results
print("\n========== RESULTS ==========")

print("Food:", food)

print("Prepared:", prepared, "portions")

print("Expected Demand:", round(predicted_demand), "portions")

print("Expected Leftover:", round(predicted_waste), "portions")

print("=============================")