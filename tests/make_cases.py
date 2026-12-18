"""Regenerate tests/cases.json from the Python calculator. The JavaScript test checks the same cases,
so both implementations must agree. Run after data/prices.json changes."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
from bus_charter_price import estimate, load_data  # noqa: E402

data = load_data()
cases = []
cities = list(data["cities"])
for i, city in enumerate(cities):
    for pax in (2, 6, 14, 28, 45, 49, 50, 80, 120):
        cases.append({"city": city, "service": "airport_transfer", "passengers": pax})
        cases.append({"city": city, "service": "city_transfer", "passengers": pax})
        cases.append({"city": city, "service": "hourly_hire", "passengers": pax, "hours": [None, 3, 4, 5.5, 8, 11][(i + pax) % 6]})
        cases.append({"city": city, "service": "day_tour", "passengers": pax, "hours": [None, 10, 12][(i + pax) % 3], "distance_km": [None, 180, 320][(i + pax) % 3]})
        cases.append({"city": city, "service": "intercity_transfer", "passengers": pax, "distance_km": [40, 150, 420][(i + pax) % 3]})
for r in data["intercity_routes"]:
    cases.append({"city": r["from"], "service": "intercity_transfer", "passengers": 40, "destination": r["to"]})
for c in cases:
    r = estimate(c["city"], c["service"], c["passengers"], c.get("hours"), c.get("distance_km"), c.get("destination"))
    c["expect"] = {k: r[k] for k in ("vehicle_class", "vehicles", "price_per_vehicle_eur", "price_from_eur")}
with open(os.path.join(HERE, "cases.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump(cases, f, indent=0)
print(len(cases), "cases")
