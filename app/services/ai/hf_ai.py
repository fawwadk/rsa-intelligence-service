import requests
import os

HF_API_URL = "https://api-inference.huggingface.co/models/facebook/bart-large-mnli"
HF_TOKEN = os.getenv("HF_TOKEN")


def classify_hf(issue_text: str) -> dict:

    headers = {
        "Authorization": f"Bearer {HF_TOKEN}"
    }

    payload = {
        "inputs": issue_text,
        "parameters": {
            "candidate_labels": [
                "BATTERY_DEAD",
                "TIRE_PUNCTURE",
                "FUEL_EMPTY",
                "ENGINE_FAILURE"
            ]
        }
    }

    response = requests.post(HF_API_URL, headers=headers, json=payload)

    result = response.json()

    # 🧠 safe parsing
    try:
        return {
            "issueType": result["labels"][0],
            "confidence": float(result["scores"][0]),
            "source": "huggingface"
        }
    except Exception:
        return {
            "issueType": "UNKNOWN",
            "confidence": 0.3,
            "source": "huggingface"
        }