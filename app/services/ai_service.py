def classify_issue(issue_text: str) -> str:
    issue_text = issue_text.lower()

    if "not starting" in issue_text or "start" in issue_text:
        return "BATTERY_DEAD"

    if "tyre" in issue_text or "puncture" in issue_text:
        return "TIRE_PUNCTURE"

    if "fuel" in issue_text or "petrol" in issue_text:
        return "FUEL_EMPTY"

    return "UNKNOWN"