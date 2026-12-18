"""Bus charter price calculator.

Estimates the guide price of a chartered vehicle with driver (sedan, minivan, minibus, midi coach or
full-size coach) for a transfer, an hourly hire, a day tour or an intercity trip in 56 cities.

The prices come from data/prices.json: guide "from" prices in EUR published by BCS Charter
(https://bcscharter.com). They are estimates for budgeting, not binding quotes.

    from bus_charter_price import estimate
    estimate("vienna", "airport_transfer", passengers=45)

Command line:

    python bus_charter_price.py vienna airport_transfer 45
    python bus_charter_price.py munich hourly_hire 30 --hours 6
    python bus_charter_price.py amsterdam intercity_transfer 49 --km 210 --to Brussels
"""
from __future__ import annotations

import argparse
import json
import math
import os

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "prices.json")
SERVICES = ("airport_transfer", "city_transfer", "hourly_hire", "day_tour", "intercity_transfer")
MIN_HIRE_HOURS = 4
DAY_TOUR_HOURS = 10
DAY_TOUR_KM = 200

_data = None


def load_data(path: str | None = None) -> dict:
    """Load the price data (cached)."""
    global _data
    if path is not None:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    if _data is None:
        with open(DATA_FILE, encoding="utf-8") as f:
            _data = json.load(f)
    return _data


def city_slug(name: str) -> str:
    return "-".join(name.strip().lower().split())


def find_city(name: str, data: dict | None = None) -> str:
    """Return the city slug for a city name, slug or airport code (e.g. "Vienna", "new-york", "VIE")."""
    data = data or load_data()
    slug = city_slug(name)
    if slug in data["cities"]:
        return slug
    code = name.strip().upper()
    for s, c in data["cities"].items():
        if code in c["airports"] or c["name"].lower() == name.strip().lower():
            return s
    raise ValueError(f"Unknown city: {name!r}. See data/cities.csv for the list.")


def vehicles_for(passengers: int, data: dict | None = None) -> tuple[str, int]:
    """Pick the vehicle class and the number of vehicles for a group.

    One vehicle up to 49 passengers. Bigger groups are split evenly over several vehicles.
    """
    data = data or load_data()
    if passengers < 1:
        raise ValueError("passengers must be at least 1")
    classes = data["vehicle_classes"]
    biggest = max(c["passengers_max"] for c in classes.values())
    count = math.ceil(passengers / biggest)
    per_vehicle = math.ceil(passengers / count)
    for key, c in classes.items():
        if c["passengers_min"] <= per_vehicle <= c["passengers_max"]:
            return key, count
    raise ValueError("no vehicle class for this group size")


def _round_up(value: float, step: int = 5) -> int:
    return int(math.ceil(round(value, 6) / step) * step)


def estimate(city: str, service: str, passengers: int, hours: float | None = None,
             distance_km: float | None = None, destination: str | None = None, data: dict | None = None) -> dict:
    """Estimate the guide price of one service.

    service: airport_transfer | city_transfer | hourly_hire | day_tour | intercity_transfer
    hours: hours of hire for hourly_hire (minimum 4) and day_tour (10 included)
    distance_km: one-way distance for intercity_transfer; total distance for day_tour (200 km included)
    destination: for intercity_transfer, a city name; a listed route uses its table price
    """
    data = data or load_data()
    if service not in SERVICES:
        raise ValueError(f"Unknown service: {service!r}. Use one of: {', '.join(SERVICES)}")
    slug = find_city(city, data)
    c = data["cities"][slug]
    vehicle, count = vehicles_for(int(passengers), data)
    p = {s: c["prices"][s][vehicle] for s in c["prices"]}
    extra_hour = (p["hourly_8h"] - p["hourly_4h"]) / 4
    per_km = data["per_km_eur"][vehicle] * c["price_level"]
    notes: list[str] = []

    if service in ("airport_transfer", "city_transfer"):
        price = p[service]
    elif service == "hourly_hire":
        h = MIN_HIRE_HOURS if hours is None else float(hours)
        if h < MIN_HIRE_HOURS:
            notes.append(f"Minimum hire is {MIN_HIRE_HOURS} hours; priced as {MIN_HIRE_HOURS} hours.")
            h = MIN_HIRE_HOURS
        price = p["hourly_4h"] + (h - 4) * extra_hour
        notes.append(f"{h:g} hours at disposal inside the city area.")
    elif service == "day_tour":
        h = DAY_TOUR_HOURS if hours is None else float(hours)
        km = DAY_TOUR_KM if distance_km is None else float(distance_km)
        price = p["day_tour_10h"] + max(0.0, h - DAY_TOUR_HOURS) * extra_hour + max(0.0, km - DAY_TOUR_KM) * per_km * 0.5
        notes.append(f"Includes up to {DAY_TOUR_HOURS} hours and {DAY_TOUR_KM} km; extra hours and km are added.")
    else:  # intercity_transfer
        price = None
        if destination:
            for r in data["intercity_routes"]:
                if r["from"] == slug and r["to"].lower() == destination.strip().lower():
                    price = r["prices"][vehicle]
                    distance_km = r["distance_km"]
                    notes.append("Listed route: table price.")
                    break
        if price is None:
            if distance_km is None:
                raise ValueError("intercity_transfer needs distance_km (or a listed destination)")
            price = max(p["hourly_4h"], float(distance_km) * per_km)
            notes.append("Estimated from the distance; the per-km rate allows for the empty return run.")

    per_vehicle = _round_up(price)
    if count > 1:
        notes.append(f"Group split over {count} vehicles.")
    return {
        "city": c["name"],
        "country": c["country"],
        "service": service,
        "passengers": int(passengers),
        "vehicle_class": vehicle,
        "vehicle_name": data["vehicle_classes"][vehicle]["name"],
        "vehicles": count,
        "price_per_vehicle_eur": per_vehicle,
        "price_from_eur": per_vehicle * count,
        "currency": "EUR",
        "distance_km": distance_km,
        "notes": notes,
        "disclaimer": "Guide price for budgeting. Parking, tolls, entrance fees and driver accommodation are not included. "
                      "Get a binding quote at https://bcscharter.com",
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Estimate a bus charter guide price (EUR).")
    ap.add_argument("city", help="city name, slug or airport code, e.g. vienna, new-york, AMS")
    ap.add_argument("service", choices=SERVICES)
    ap.add_argument("passengers", type=int)
    ap.add_argument("--hours", type=float)
    ap.add_argument("--km", type=float, dest="distance_km")
    ap.add_argument("--to", dest="destination")
    ap.add_argument("--json", action="store_true", help="print the full result as JSON")
    a = ap.parse_args(argv)
    r = estimate(a.city, a.service, a.passengers, a.hours, a.distance_km, a.destination)
    if a.json:
        print(json.dumps(r, indent=2, ensure_ascii=False))
    else:
        v = f"{r['vehicles']} x {r['vehicle_name']}" if r["vehicles"] > 1 else r["vehicle_name"]
        print(f"{r['city']}, {r['service']}, {r['passengers']} passengers: from EUR {r['price_from_eur']} ({v})")
        for n in r["notes"]:
            print("  - " + n)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
