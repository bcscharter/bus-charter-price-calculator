"""Run: python -m unittest discover tests"""
import json
import os
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "python"))
from bus_charter_price import estimate, find_city, load_data, vehicles_for  # noqa: E402

DATA = load_data()
CLASSES = list(DATA["vehicle_classes"])


class DataTest(unittest.TestCase):
    def test_every_city_has_every_price(self):
        for slug, c in DATA["cities"].items():
            for service in DATA["services"]:
                for v in CLASSES:
                    self.assertGreater(c["prices"][service][v], 0, f"{slug} {service} {v}")

    def test_bigger_vehicle_never_cheaper(self):
        for slug, c in DATA["cities"].items():
            for service, row in c["prices"].items():
                values = [row[v] for v in CLASSES]
                self.assertEqual(values, sorted(values), f"{slug} {service}")

    def test_longer_service_never_cheaper(self):
        for slug, c in DATA["cities"].items():
            for v in CLASSES:
                p = c["prices"]
                self.assertLessEqual(p["airport_transfer"][v], p["hourly_4h"][v], slug)
                self.assertLessEqual(p["city_transfer"][v], p["hourly_4h"][v], slug)
                self.assertLess(p["hourly_4h"][v], p["hourly_8h"][v], slug)
                self.assertLessEqual(p["hourly_8h"][v], p["day_tour_10h"][v], slug)

    def test_no_internal_fields(self):
        text = json.dumps(DATA).lower()
        for word in ("purchase", "supplier", "markup", "margin", "net_rate"):
            self.assertNotIn(word, text)


class CalculatorTest(unittest.TestCase):
    def test_vehicle_choice(self):
        self.assertEqual(vehicles_for(1), ("sedan", 1))
        self.assertEqual(vehicles_for(7), ("minivan", 1))
        self.assertEqual(vehicles_for(16), ("minibus", 1))
        self.assertEqual(vehicles_for(30), ("midi_coach", 1))
        self.assertEqual(vehicles_for(49), ("coach", 1))
        self.assertEqual(vehicles_for(50), ("midi_coach", 2))
        self.assertEqual(vehicles_for(98), ("coach", 2))
        self.assertEqual(vehicles_for(120), ("coach", 3))

    def test_city_lookup(self):
        self.assertEqual(find_city("Vienna"), "vienna")
        self.assertEqual(find_city("new york"), "new-york")
        self.assertEqual(find_city("AMS"), "amsterdam")
        with self.assertRaises(ValueError):
            find_city("Atlantis")

    def test_table_price_is_returned(self):
        r = estimate("vienna", "airport_transfer", 45)
        self.assertEqual(r["price_from_eur"], DATA["cities"]["vienna"]["prices"]["airport_transfer"]["coach"])

    def test_hours(self):
        four = estimate("munich", "hourly_hire", 30, hours=4)["price_from_eur"]
        self.assertEqual(estimate("munich", "hourly_hire", 30, hours=2)["price_from_eur"], four)
        self.assertEqual(estimate("munich", "hourly_hire", 30, hours=8)["price_from_eur"],
                         DATA["cities"]["munich"]["prices"]["hourly_8h"]["midi_coach"])
        self.assertGreater(estimate("munich", "hourly_hire", 30, hours=6)["price_from_eur"], four)

    def test_listed_route(self):
        r = estimate("amsterdam", "intercity_transfer", 45, destination="Brussels")
        self.assertEqual(r["distance_km"], 210)
        with self.assertRaises(ValueError):
            estimate("amsterdam", "intercity_transfer", 45)

    def test_cases_file(self):
        with open(os.path.join(HERE, "cases.json"), encoding="utf-8") as f:
            cases = json.load(f)
        self.assertGreater(len(cases), 1000)
        for c in cases:
            r = estimate(c["city"], c["service"], c["passengers"], c.get("hours"), c.get("distance_km"), c.get("destination"))
            self.assertEqual({k: r[k] for k in c["expect"]}, c["expect"], c)


if __name__ == "__main__":
    unittest.main()
