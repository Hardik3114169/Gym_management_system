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
    "ml/workout_dataset.csv"
)

# Convert text to numbers

goal_encoder = LabelEncoder()

workout_encoder = LabelEncoder()

data["goal"] = goal_encoder.fit_transform(
    data["goal"]
)

data["workout"] = (
    workout_encoder.fit_transform(
        data["workout"]
    )
)

# Features

X = data[["age", "bmi", "goal"]]

# Target

y = data["workout"]

# Train model

model = DecisionTreeClassifier()

model.fit(X, y)

# Save model

joblib.dump(model, "ml/workout_model.pkl")

# Save encoders

joblib.dump(
    goal_encoder,
    "ml/goal_encoder.pkl"
)

joblib.dump(
    workout_encoder,
    "ml/workout_encoder.pkl"
)

print("Model trained successfully")