"""Generate the Markdown price pages from data/prices.json.

Writes docs/price-tables.md, docs/intercity-routes.md, docs/cities/<city>.md and the table block in README.md.
Run after the data changes: python scripts/build_docs.py
"""
import json
import os
import re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
with open(os.path.join(ROOT, "data", "prices.json"), encoding="utf-8") as f:
    D = json.load(f)

V = list(D["vehicle_classes"])
VN = {v: D["vehicle_classes"][v]["name"] for v in V}
SEATS = {v: f"{D['vehicle_classes'][v]['passengers_min']}-{D['vehicle_classes'][v]['passengers_max']}" for v in V}
S = list(D["services"])
SHORT = {"airport_transfer": "Airport transfer", "city_transfer": "City transfer", "hourly_4h": "4-hour hire",
         "hourly_8h": "8-hour hire", "day_tour_10h": "Day tour (10 h, 200 km)"}
UPDATED = "December 2026"
SITE = "https://bcscharter.com"
eur = lambda n: f"€{n:,}"


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text.rstrip() + "\n")


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join(["---"] + ["---:"] * (len(header) - 1)) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def city_page(slug, c):
    n = c["name"]
    p = c["prices"]
    head = ["Service"] + [f"{VN[v]} ({SEATS[v]} pax)" for v in V]
    rows = [[SHORT[s]] + [eur(p[s][v]) for v in V] for s in S]
    routes = [r for r in D["intercity_routes"] if r["from"] == slug]
    airports = ", ".join(c["airports"]) if c["airports"] else "-"
    hour = lambda v: round((p["hourly_8h"][v] - p["hourly_4h"][v]) / 4)
    t = [f"# Bus charter prices in {n}, {c['country']}", "",
         f"Guide prices for hiring a vehicle with driver in {n}: sedan, minivan, minibus, midi coach and full-size coach. "
         f"Prices are in EUR per vehicle, \"from\" level, updated {UPDATED}. Source: [BCS Charter]({SITE}).", "",
         f"- Country: {c['country']} ({c['country_code']})", f"- Airports: {airports}",
         f"- Price level: {c['price_level']:.2f} (1.00 = the typical level of the main cities in this dataset)", "",
         "## Price table", "", table(head, rows), "",
         "Each price is for one vehicle with a professional driver and fuel. Parking, road tolls, city entry permits, "
         "entrance fees and driver accommodation on overnight trips are not included.", "",
         "## Quick answers", "",
         f"- **How much does a coach cost in {n}?** A full-size coach ({SEATS['coach']} passengers) costs from {eur(p['hourly_4h']['coach'])} for 4 hours, "
         f"from {eur(p['hourly_8h']['coach'])} for 8 hours and from {eur(p['day_tour_10h']['coach'])} for a day tour of up to 10 hours and 200 km.",
         f"- **How much is a {n} airport transfer for a group?** From {eur(p['airport_transfer']['minibus'])} by minibus (up to 16 passengers), "
         f"from {eur(p['airport_transfer']['midi_coach'])} by midi coach (up to 30) and from {eur(p['airport_transfer']['coach'])} by full-size coach (up to 49).",
         f"- **How much is a private airport transfer in {n}?** From {eur(p['airport_transfer']['sedan'])} by sedan (up to 3 passengers) "
         f"and from {eur(p['airport_transfer']['minivan'])} by minivan (up to 7).",
         f"- **What does an extra hour cost?** About {eur(hour('minibus'))} per hour for a minibus and {eur(hour('coach'))} per hour for a full-size coach.",
         f"- **What does a coach cost per person?** A full 49-seat coach on an airport transfer works out at about "
         f"{eur(round(p['airport_transfer']['coach'] / 49))} per person; a day tour at about {eur(round(p['day_tour_10h']['coach'] / 49))} per person.", ""]
    if routes:
        t += [f"## Intercity transfers from {n}", "",
              table(["Route", "Distance"] + [VN[v] for v in V],
                    [[f"{n} - {r['to']}", f"{r['distance_km']} km"] + [eur(r["prices"][v]) for v in V] for r in routes]), "",
              "One-way prices. A long transfer includes the vehicle's empty return run.", ""]
    t += ["## Get an exact quote", "",
          f"These are guide prices for budgeting. The exact price depends on the date, the route and availability. "
          f"Get a binding quote in a few minutes at [bcscharter.com]({SITE}).", "",
          f"[All cities](../price-tables.md) · [How bus charter pricing works](../how-pricing-works.md)"]
    return "\n".join(t)


names = sorted(D["cities"].items(), key=lambda kv: kv[1]["name"])
for slug, c in names:
    write(f"docs/cities/{slug}.md", city_page(slug, c))

# all cities, one table per service
t = ["# Bus charter price tables by city", "",
     f"Guide \"from\" prices in EUR per vehicle with driver, {len(D['cities'])} cities, updated {UPDATED}. Source: [BCS Charter]({SITE}). "
     "The same numbers are in [data/prices.csv](../data/prices.csv) and [data/prices.json](../data/prices.json).", ""]
for s in S:
    t += [f"## {D['services'][s]}", "",
          table(["City"] + [f"{VN[v]} ({SEATS[v]})" for v in V],
                [[f"[{c['name']}](cities/{slug}.md)"] + [eur(c["prices"][s][v]) for v in V] for slug, c in names]), ""]
write("docs/price-tables.md", "\n".join(t))

# intercity routes
t = ["# Intercity bus and coach transfer prices", "",
     f"One-way guide prices in EUR per vehicle with driver for {len(D['intercity_routes'])} popular routes, updated {UPDATED}. "
     f"Source: [BCS Charter]({SITE}). Data: [data/intercity_routes.csv](../data/intercity_routes.csv).", "",
     table(["Route", "Distance"] + [VN[v] for v in V],
           [[f"{D['cities'][r['from']]['name']} - {r['to']}", f"{r['distance_km']} km"] + [eur(r["prices"][v]) for v in V] for r in D["intercity_routes"]]), "",
     "## Routes that are not listed", "",
     "For other routes the calculator multiplies the one-way distance by a per-km rate and by the price level of the departure city:", "",
     table(["Vehicle", "EUR per km"], [[VN[v], f"{D['per_km_eur'][v]:.1f}"] for v in V]), "",
     "The rate looks high next to a line-bus ticket because a one-way charter also pays for the driver's day and the empty run back to the depot. "
     "The price is never lower than a 4-hour hire in the departure city."]
write("docs/intercity-routes.md", "\n".join(t))

# README block: full-size coach and minibus in the main cities (the full list is in docs/price-tables.md)
rows = [[f"[{c['name']}](docs/cities/{slug}.md)", c["country"], eur(c["prices"]["airport_transfer"]["minibus"]), eur(c["prices"]["airport_transfer"]["coach"]),
         eur(c["prices"]["hourly_4h"]["coach"]), eur(c["prices"]["hourly_8h"]["coach"]), eur(c["prices"]["day_tour_10h"]["coach"])] for slug, c in names if c.get("basis") == "market"]
block = table(["City", "Country", "Airport transfer, minibus (16)", "Airport transfer, coach (49)", "Coach, 4 hours", "Coach, 8 hours", "Coach, day tour"], rows)
block = block.replace("|---|---:|", "|---|---|", 1)
path = os.path.join(ROOT, "README.md")
if os.path.exists(path):
    with open(path, encoding="utf-8") as f:
        readme = f.read()
    new, n = re.subn(r"(<!-- prices:start -->\n).*?(<!-- prices:end -->)", lambda m: m.group(1) + block + "\n" + m.group(2), readme, flags=re.S)
    if n:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(new)
print(len(names), "city pages written")
