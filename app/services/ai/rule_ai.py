def classify_rule_based(issue_text: str) -> dict:

    text = issue_text.lower()

    #BATTERY ISSUE
    if any(word in text for word in ["not starting", "start", "ignition", "self start", "dead battery"]):
        return {
            "issueType": "BATTERY_DEAD",
            "confidence": 0.85,
            "source": "rule_engine"
        }

    # TYRE ISSUE
    if any(word in text for word in ["tyre", "tire", "puncture", "flat", "wheel burst"]):
        return {
            "issueType": "TIRE_PUNCTURE",
            "confidence": 0.9,
            "source": "rule_engine"
        }

    # FUEL ISSUE
    if any(word in text for word in ["fuel", "petrol", "diesel", "empty tank", "no fuel"]):
        return {
            "issueType": "FUEL_EMPTY",
            "confidence": 0.95,
            "source": "rule_engine"
        }

    # ENGINE ISSUE
    if any(word in text for word in ["engine", "overheat", "smoke", "breakdown"]):
        return {
            "issueType": "ENGINE_FAILURE",
            "confidence": 0.8,
            "source": "rule_engine"
        }

    # DEFAULT
    return {
        "issueType": "UNKNOWN",
        "confidence": 0.3,
        "source": "rule_engine"
    }