import joblib


# Load model

model = joblib.load(
    "ml/diet_model.pkl"
)

goal_encoder = joblib.load(
    "ml/diet_goal_encoder.pkl"
)

diet_encoder = joblib.load(
    "ml/diet_encoder.pkl"
)


def predict_diet(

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

    diet = (
        diet_encoder.inverse_transform(
            prediction
        )[0]
    )

    return diet