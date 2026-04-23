def rank_drivers(data):
    drivers = data.get("drivers", [])

    # simple scoring logic (upgrade later to ML)
    for d in drivers:
        d["score"] = (
            d["rating"] * 0.5 +
            (1 / (d["distance"] + 1)) * 0.5
        )

    sorted_drivers = sorted(drivers, key=lambda x: x["score"], reverse=True)

    return {"ranked_drivers": sorted_drivers}