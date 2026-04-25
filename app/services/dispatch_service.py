from app.constants.issue_codes import ISSUE_CODES
from app.services.location_service import find_nearest_mechanic
from app.services.eta_service import calculate_eta


def process_request(data, mechanics):
    """
    Main dispatch orchestrator
    """

    #print("Incoming request For mechanics:", mechanics)
    print("Incoming data form assistance service:",data)

    # Extract data
    user_location = data.get("userLocation", {})
    user_lat = user_location.get("latitude")
    user_lng = user_location.get("longitude")
    issue_code = data.get("issueCode")
    issue_text = data.get("issueText", "")

    # print("Issue Text:", issue_text)

    # Get issue rule
    rule = ISSUE_CODES.get(issue_code, {
        "message": "General inspection required",
        "priority": "LOW"
    })

    # Find nearest mechanic
    mechanic, distance = find_nearest_mechanic(
        user_lat,
        user_lng,
        mechanics
    )

    #  Calculate ETA
    eta = calculate_eta(distance)

    #  Final response
    response = {
        "requestId": data.get("requestId"),
        "message": rule["message"],
        "priority": rule["priority"],
        "mechanicId": mechanic["id"] if mechanic else None,
        "distance_km": round(distance, 2),
        "eta_minutes": eta
    }

    print("Dispatch Response:", response)

    return response