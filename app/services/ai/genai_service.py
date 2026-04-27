from openai import OpenAI
import os
import json

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def classify_with_genai(issue_text: str, issue_code: str = None):

    prompt = f"""
You are a roadside assistance AI system.

Classify the issue into:
- BATTERY_DEAD
- TIRE_PUNCTURE
- FUEL_EMPTY
- ENGINE_FAILURE
- UNKNOWN

User issue:
{issue_text}
"""

    if issue_code:
        prompt += f"\nUser hint issueCode: {issue_code}\n"

    prompt += """
Return ONLY JSON:
{
  "issueType": "",
  "confidence": 0.0,
  "reason": ""
}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return json.loads(response.choices[0].message.content)