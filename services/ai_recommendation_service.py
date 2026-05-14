def get_workout_recommendation(

    goal,

    experience
):

    if goal == "Weight Loss":

        if experience == "Beginner":

            return [

                "Walking",

                "Cycling",

                "Jump Rope",

                "Bodyweight Squats"
            ]

        elif experience == "Intermediate":

            return [

                "Running",

                "HIIT",

                "Burpees",

                "Deadlifts"
            ]


    elif goal == "Muscle Gain":

        return [

            "Bench Press",

            "Deadlift",

            "Pull Ups",

            "Squats"
        ]


    return ["General Fitness"]

def get_diet_recommendation(goal):

    if goal == "Weight Loss":

        return [

            "Oats",

            "Salad",

            "Boiled Eggs",

            "Green Tea"
        ]


    elif goal == "Muscle Gain":

        return [

            "Chicken Breast",

            "Rice",

            "Eggs",

            "Protein Shake"
        ]


    return ["Balanced Diet"]