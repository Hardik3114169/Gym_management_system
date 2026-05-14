import requests


OLLAMA_URL = (
    "http://localhost:11434/api/generate"
)


def chatbot_response(message: str):

    prompt = f"""

    You are an AI Gym Assistant.

    Help users with:
    - workouts
    - diet
    - fitness
    - muscle gain
    - weight loss
    - gym guidance

    User Question:
    {message}

    """

    response = requests.post(

        OLLAMA_URL,

        json={

            "model": "tinyllama",

            "prompt": prompt,

            "stream": False
        }
    )

    data = response.json()

    return data["response"]