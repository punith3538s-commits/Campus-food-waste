import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import OneHotEncoder
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import mean_absolute_error

import joblib

# 1. Load dataset
df = pd.read_csv("improved_food_waste_dataset.csv")

print("Dataset loaded successfully!")

# 2. Select input features
X = df[
    [
        "Day",
        "Food_Item",
        "Student_Count",
        "Weather",
        "Event"
    ]
]

# 3. Select target
y = df["Sold"]

# 4. Identify categorical columns
categorical_features = [
    "Day",
    "Food_Item",
    "Weather",
    "Event"
]

# 5. Convert text into numbers
preprocessor = ColumnTransformer(
    transformers=[
        (
            "encoder",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        )
    ],
    remainder="passthrough"
)

# 6. Create AI model
model = Pipeline(
    steps=[
        ("preprocessor", preprocessor),
        (
            "regressor",
            RandomForestRegressor(
                n_estimators=100,
                random_state=42
            )
        )
    ]
)

# 7. Divide data into training and testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

# 8. Train AI model
model.fit(X_train, y_train)

print("AI model trained successfully!")

# 9. Test the model
predictions = model.predict(X_test)

# 10. Calculate prediction error
mae = mean_absolute_error(y_test, predictions)

print("Mean Absolute Error:", round(mae, 2))

# 11. Save trained model
joblib.dump(model, "food_demand_model.pkl")

print("AI model saved successfully!")