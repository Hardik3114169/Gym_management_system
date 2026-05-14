import pandas as pd

from sklearn.preprocessing import (
    LabelEncoder
)

from sklearn.tree import (
    DecisionTreeClassifier
)

# pyrefly: ignore [missing-import]
import joblib


# Load dataset

data = pd.read_csv(
    "ml/diet_dataset.csv"
)

# Encode text columns

goal_encoder = LabelEncoder()

diet_encoder = LabelEncoder()

data["goal"] = goal_encoder.fit_transform(
    data["goal"]
)

data["diet"] = diet_encoder.fit_transform(
    data["diet"]
)

# Features

X = data[["age", "bmi", "goal"]]

# Target

y = data["diet"]

# Train model

model = DecisionTreeClassifier()

model.fit(X, y)

# Save model

joblib.dump(
    model,
    "ml/diet_model.pkl"
)

# Save encoders

joblib.dump(
    goal_encoder,
    "ml/diet_goal_encoder.pkl"
)

joblib.dump(
    diet_encoder,
    "ml/diet_encoder.pkl"
)

print("Diet model trained successfully")