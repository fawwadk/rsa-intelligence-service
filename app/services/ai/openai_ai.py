from openai import OpenAI
import os

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def classify_openai(issue_text: str, issue_code: str = None):

    prompt = f"""
You are a roadside assistance AI.

Classify the issue into:
- BATTERY_DEAD
- TIRE_PUNCTURE
- FUEL_EMPTY
- ENGINE_FAILURE
- UNKNOWN

User issue text:
"{issue_text}"
"""

    #  ADD HINT (IMPORTANT PART)
    if issue_code:
        prompt += f"\nUser suggested issueCode (hint): {issue_code}\n"

    prompt += """
Return ONLY JSON:
{
  "issueType": "",
  "confidence": 0-1
}
"""

    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content