# pyrefly: ignore [missing-import]
import joblib


# Load model

model = joblib.load(
    "ml/workout_model.pkl"
)

goal_encoder = joblib.load(
    "ml/goal_encoder.pkl"
)

workout_encoder = joblib.load(
    "ml/workout_encoder.pkl"
)


def predict_workout(

    age,

    bmi,

    goal
):

    goal_encoded = (
        goal_encoder.transform([goal])[0]
    )

    prediction = model.predict([[
        age,
        bmi,
        goal_encoded
    ]])

    workout = (
        workout_encoder.inverse_transform(
            prediction
        )[0]
    )

    return workout