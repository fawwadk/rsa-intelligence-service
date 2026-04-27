from app.clients.auth_client import get_mechanics
from app.constants.issue_codes import ISSUE_CODES
from app.services.location_service import find_nearest_mechanic
from app.services.eta_service import calculate_eta
from app.services.ai.ai_service import classify_issue
from app.services.ai.genai_service import classify_with_genai

def process_request(data):
  
    mechanics = get_mechanics()

    if not mechanics:
        return {
            "requestId": data.get("requestId"),
            "error": "No mechanics available"
        }
    
    user_location = data.get("userLocation", {})
    user_lat = user_location.get("latitude")
    user_lng = user_location.get("longitude")

    if not user_lat or not user_lng:
        return {
            "requestId": data.get("requestId"),
            "error": "Invalid user location"
        }

   
    issue_code = data.get("issueCode")
    issue_text = data.get("issueText", "")

    rule = ISSUE_CODES.get(issue_code, {
        "message": "General inspection required",
        "priority": "LOW"
    })

    ai_result = classify_with_genai(issue_text, issue_code)

    print("GenAI Result:", ai_result)
    
    # ai_result = classify_issue(issue_text)

    # print("AI Classification Result:", ai_result)

    #STEP 5: Find nearest mechanic
    mechanic, distance = find_nearest_mechanic(
        user_lat,
        user_lng,
        mechanics
    )

    #STEP 6: ETA calculation
    eta = calculate_eta(distance)

    mechanic_id = mechanic.get("id") if mechanic else None

    # FINAL RESPONSE
    response = {
        "requestId": data.get("requestId"),
        "message": rule["message"],
        "priority": rule["priority"],
        "ai": ai_result,
        "mechanicId": mechanic_id,
        "distance_km": round(distance, 2),
        "eta_minutes": eta
    }

    print("Dispatch Response:", response)

    return response