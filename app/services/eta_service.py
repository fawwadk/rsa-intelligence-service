def calculate_eta(distance_km: float, speed_kmh: float = 30) -> int:
    """
    Calculate ETA in minutes based on distance.
    Default speed assumes bike mechanic movement.
    """

    if distance_km <= 0:
        return 0

    eta_minutes = (distance_km / speed_kmh) * 60

    return int(round(eta_minutes))