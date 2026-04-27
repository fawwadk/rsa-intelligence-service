import os

from app.services.ai.rule_ai import classify_rule_based
#from app.services.ai.hf_ai import classify_hf
#from app.services.ai.ollama_ai import classify_ollama
from app.services.ai.openai_ai import classify_openai


def classify_issue(issue_text: str):

    AI_ENABLED = os.getenv("AI_ENABLED", "false").lower() == "true"
    AI_MODE = os.getenv("AI_MODE", "RULE")

    
    if not AI_ENABLED:
        return classify_rule_based(issue_text)

    
    if AI_MODE == "OPENAI":
        return classify_openai(issue_text)

    # if AI_MODE == "HF":
    #     return classify_hf(issue_text)

    # if AI_MODE == "OLLAMA":
    #     return classify_ollama(issue_text)

    # fallback
    return classify_rule_based(issue_text)