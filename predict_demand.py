import joblib
import pandas as pd

# Load trained AI model
model = joblib.load("food_demand_model.pkl")

print("================================")
print(" CAMPUS FOOD DEMAND PREDICTION")
print("================================")

# Get information from user

day = input("Enter day (Monday, Tuesday, etc.): ")

food = input("Enter food item: ")

students = int(input("Enter student count: "))

weather = input("Enter weather (Sunny, Cloudy, Rainy): ")

event = input("Is there a college event? (Yes/No): ")

# Prepare input data
new_data = pd.DataFrame([{
    "Day": day,
    "Food_Item": food,
    "Student_Count": students,
    "Weather": weather,
    "Event": event
}])

# Predict demand
prediction = model.predict(new_data)

# Display result
print("\n================================")
print(" FOOD DEMAND PREDICTION RESULT")
print("================================")

print("Food Item:", food)

print("Expected Demand:", round(prediction[0]), "portions")

print("================================")