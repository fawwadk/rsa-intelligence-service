from app.utils.haversine import haversine


def find_nearest_mechanic(user_lat, user_lng, mechanics):
    """
    Returns nearest available mechanic + distance
    """

    nearest_mechanic = None
    min_distance = float("inf")
    
    for mechanic in mechanics:

        # skip unavailable mechanics
        if not mechanic.get("available", True):
            continue

        distance = haversine(
            user_lat,
            user_lng,
            mechanic["latitude"],
            mechanic["longitude"]
        )

        

        if distance < min_distance:
            min_distance = distance
            nearest_mechanic = mechanic

    return nearest_mechanic, min_distance