import requests
import os

AUTH_SERVICE_URL = os.getenv("AUTH_SERVICE_URL")
INTERNAL_KEY = os.getenv("INTERNAL_KEY")

def get_mechanics():

    response = requests.get(
        f"{AUTH_SERVICE_URL}/internal/mechanics",
        headers={
            "x-internal-key": INTERNAL_KEY
        }
    )

    response.raise_for_status()

    return response.json()