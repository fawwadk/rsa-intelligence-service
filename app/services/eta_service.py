def calculate_eta(data):
    

    distance_km = data.get("distance_km", 5)
    traffic_factor = data.get("traffic_factor", 1.2)

    eta = (distance_km / 30) * 60 * traffic_factor

    return round(eta, 2)