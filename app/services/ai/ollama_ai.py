import requests

OLLAMA_URL = "http://localhost:11434/api/generate"


def classify_ollama(issue_text: str) -> dict:

    prompt = f"""
You are a vehicle roadside assistant AI.

Classify this issue into:
- BATTERY_DEAD
- TIRE_PUNCTURE
- FUEL_EMPTY
- ENGINE_FAILURE
- UNKNOWN

Return ONLY JSON:
{{
  "issueType": "",
  "confidence": 0-1
}}

Issue: {issue_text}
"""

    response = requests.post(
        OLLAMA_URL,
        json={
            "model": "mistral",
            "prompt": prompt,
            "stream": False
        }
    )

    try:
        output = response.json()["response"]

        # simple fallback parsing
        return {
            "issueType": "UNKNOWN",
            "confidence": 0.6,
            "raw": output,
            "source": "ollama"
        }

    except Exception:
        return {
            "issueType": "UNKNOWN",
            "confidence": 0.3,
            "source": "ollama"
        }