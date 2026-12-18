# Bus Charter and Bus Rental Price Calculator

Open data and a small calculator for bus charter and bus rental prices: the cost of hiring a bus, coach, minibus, minivan or sedan with driver in 218 cities in 39 countries: all of Europe, plus New York.

- **5,450 guide prices**: 218 cities × 5 services × 5 vehicle sizes, in EUR.
- **72 intercity routes** with one-way prices.
- **A calculator** in Python and JavaScript with no dependencies.
- **A plain-language explanation** of how charter pricing works.

The prices are guide "from" prices published by [BCS Charter](https://bcscharter.com), a charter company that arranges coaches and chauffeured vehicles for groups. They are meant for budgeting. For a binding price, use the quote form at [bcscharter.com](https://bcscharter.com) or contact BCS at [bcs-bus.com](https://bcs-bus.com). Data updated December 2026.

"Bus charter", "bus rental", "charter bus rental", "coach hire" and "coach rental" mean the same service here: the whole vehicle with a professional driver, booked for your group. Self-drive rental without a driver is not covered.

**Using an AI assistant?** The same prices are available as a public MCP server: `https://bcscharter.com/mcp` (no login). See [bcscharter/bus-charter-mcp](https://github.com/bcscharter/bus-charter-mcp).

## How much does it cost to charter or rent a bus?

Typical guide prices for a full-size coach with driver (up to 49 passengers) and for a minibus (up to 16) in the main cities:

<!-- prices:start -->
| City | Country | Airport transfer, minibus (16) | Airport transfer, coach (49) | Coach, 4 hours | Coach, 8 hours | Coach, day tour |
|---|---|---:|---:|---:|---:|---:|
| [Amsterdam](docs/cities/amsterdam.md) | Netherlands | €490 | €490 | €830 | €1,330 | €1,725 |
| [Barcelona](docs/cities/barcelona.md) | Spain | €390 | €390 | €550 | €920 | €1,110 |
| [Basel](docs/cities/basel.md) | Switzerland | €800 | €880 | €1,800 | €2,325 | €2,625 |
| [Bergen](docs/cities/bergen.md) | Norway | €480 | €550 | €1,060 | €2,025 | €2,525 |
| [Berlin](docs/cities/berlin.md) | Germany | €510 | €550 | €1,090 | €1,750 | €1,925 |
| [Brussels](docs/cities/brussels.md) | Belgium | €450 | €450 | €930 | €1,310 | €1,575 |
| [Budapest](docs/cities/budapest.md) | Hungary | €340 | €370 | €600 | €1,060 | €1,800 |
| [Cologne](docs/cities/cologne.md) | Germany | €530 | €530 | €1,330 | €1,725 | €1,950 |
| [Copenhagen](docs/cities/copenhagen.md) | Denmark | €500 | €500 | €1,000 | €1,900 | €2,225 |
| [Dusseldorf](docs/cities/dusseldorf.md) | Germany | €670 | €670 | €1,330 | €1,725 | €1,950 |
| [Eindhoven](docs/cities/eindhoven.md) | Netherlands | €630 | €690 | €1,310 | €1,725 | €1,950 |
| [Florence](docs/cities/florence.md) | Italy | €670 | €750 | €900 | €1,800 | €2,750 |
| [Frankfurt](docs/cities/frankfurt.md) | Germany | €600 | €600 | €910 | €1,625 | €2,025 |
| [Geneva](docs/cities/geneva.md) | Switzerland | €590 | €590 | €1,220 | €1,625 | €1,925 |
| [Hamburg](docs/cities/hamburg.md) | Germany | €530 | €530 | €600 | €1,490 | €1,650 |
| [Helsinki](docs/cities/helsinki.md) | Finland | €340 | €340 | €720 | €1,400 | €1,600 |
| [Lisbon](docs/cities/lisbon.md) | Portugal | €290 | €350 | €560 | €870 | €1,010 |
| [London](docs/cities/london.md) | United Kingdom | €590 | €750 | €1,010 | €1,650 | €1,875 |
| [Madrid](docs/cities/madrid.md) | Spain | €380 | €380 | €650 | €1,300 | €1,650 |
| [Malaga](docs/cities/malaga.md) | Spain | €295 | €320 | €480 | €760 | €980 |
| [Milan](docs/cities/milan.md) | Italy | €530 | €640 | €910 | €1,190 | €1,450 |
| [Munich](docs/cities/munich.md) | Germany | €580 | €580 | €990 | €1,625 | €1,775 |
| [New York](docs/cities/new-york.md) | United States | €810 | €1,060 | €1,270 | €2,550 | €3,175 |
| [Nice](docs/cities/nice.md) | France | €580 | €580 | €670 | €1,330 | €1,675 |
| [Oslo](docs/cities/oslo.md) | Norway | €370 | €370 | €970 | €1,550 | €1,825 |
| [Paris](docs/cities/paris.md) | France | €650 | €670 | €890 | €1,320 | €1,650 |
| [Porto](docs/cities/porto.md) | Portugal | €460 | €460 | €710 | €920 | €1,010 |
| [Prague](docs/cities/prague.md) | Czech Republic | €285 | €285 | €1,060 | €2,125 | €2,650 |
| [Riga](docs/cities/riga.md) | Latvia | €440 | €450 | €740 | €1,230 | €1,350 |
| [Rome](docs/cities/rome.md) | Italy | €510 | €580 | €730 | €1,280 | €1,550 |
| [Rotterdam](docs/cities/rotterdam.md) | Netherlands | €580 | €630 | €970 | €1,600 | €1,925 |
| [Salzburg](docs/cities/salzburg.md) | Austria | €650 | €710 | €1,410 | €2,450 | €2,700 |
| [Seville](docs/cities/seville.md) | Spain | €560 | €610 | €780 | €1,550 | €1,950 |
| [Stockholm](docs/cities/stockholm.md) | Sweden | €710 | €730 | €1,170 | €2,150 | €2,350 |
| [Stuttgart](docs/cities/stuttgart.md) | Germany | €680 | €680 | €760 | €1,525 | €1,900 |
| [Tallinn](docs/cities/tallinn.md) | Estonia | €480 | €520 | €580 | €1,300 | €1,440 |
| [Valencia](docs/cities/valencia.md) | Spain | €630 | €630 | €830 | €1,340 | €1,525 |
| [Venice](docs/cities/venice.md) | Italy | €700 | €700 | €1,250 | €2,150 | €2,550 |
| [Vienna](docs/cities/vienna.md) | Austria | €450 | €450 | €720 | €1,550 | €1,725 |
| [Vilnius](docs/cities/vilnius.md) | Lithuania | €430 | €460 | €640 | €1,000 | €1,180 |
| [Warsaw](docs/cities/warsaw.md) | Poland | €310 | €620 | €850 | €1,400 | €1,675 |
| [Zurich](docs/cities/zurich.md) | Switzerland | €540 | €620 | €1,140 | €1,725 | €2,200 |
<!-- prices:end -->

All 218 cities and all five vehicle sizes: [docs/price-tables.md](docs/price-tables.md). One page per city: [docs/cities/](docs/cities/). Intercity routes: [docs/intercity-routes.md](docs/intercity-routes.md).

## Vehicle sizes

| Class | Passengers | Example |
|---|---:|---|
| `sedan` | 1-3 | Mercedes E-Class or similar |
| `minivan` | 4-7 | Mercedes V-Class or similar |
| `minibus` | 8-16 | Mercedes Sprinter or similar |
| `midi_coach` | 17-30 | 30-seat midi coach |
| `coach` | 31-49 | 49-seat touring coach |

Groups of 50 or more are split over several vehicles.

## Services

| Service | Meaning |
|---|---|
| `airport_transfer` | One way between the airport and a hotel in the city |
| `city_transfer` | One way, point to point inside the city |
| `hourly_hire` | Vehicle and driver at disposal, minimum 4 hours |
| `day_tour` | Up to 10 hours and 200 km, extra hours and kilometres added |
| `intercity_transfer` | One way between two cities, priced by distance |

Every price is for one vehicle with a professional driver and fuel. Parking, tolls, city permits, entrance fees and driver accommodation are not included.

## Use the calculator

Python 3.9+:

```bash
python python/bus_charter_price.py vienna airport_transfer 45
# Vienna, airport_transfer, 45 passengers: from EUR 450 (Full-size coach)

python python/bus_charter_price.py munich hourly_hire 30 --hours 6
python python/bus_charter_price.py amsterdam intercity_transfer 80 --to Brussels
python python/bus_charter_price.py AMS day_tour 16 --hours 12 --km 320 --json
```

```python
from bus_charter_price import estimate

r = estimate("lisbon", "airport_transfer", passengers=28)
print(r["vehicle_name"], r["price_from_eur"])
```

Node.js 18+:

```bash
node js/bus-charter-price.mjs paris hourly_hire 49 --hours 8
```

```js
import { estimate } from './js/bus-charter-price.mjs';

const r = estimate({ city: 'rome', service: 'day_tour', passengers: 40 });
console.log(r.vehicle_name, r.price_from_eur);
```

A city can be given by name (`Vienna`), slug (`new-york`) or airport code (`VIE`).

## How the estimate is calculated

1. **Vehicle.** The class is chosen by the number of passengers. More than 49 passengers means several vehicles of equal size.
2. **Transfers.** Airport and city transfers use the table price for the city and the vehicle class.
3. **Hourly hire.** Four hours is the minimum. Each extra hour costs a quarter of the difference between the 8-hour and the 4-hour price.
4. **Day tour.** The table price covers 10 hours and 200 km. Extra hours are charged at the hourly rate, extra kilometres at half the per-km rate.
5. **Intercity.** A listed route uses its table price. Any other route is the distance multiplied by the per-km rate of the vehicle and the price level of the departure city, and never less than a 4-hour hire.
6. **Total.** The price of one vehicle, rounded up to €5, multiplied by the number of vehicles.

The reasoning behind these rules is in [docs/how-pricing-works.md](docs/how-pricing-works.md).

## Data files

| File | Content |
|---|---|
| [data/prices.json](data/prices.json) | Everything: vehicle classes, services, cities, prices, routes, per-km rates |
| [data/prices.csv](data/prices.csv) | One row per city, service and vehicle class (5,450 rows) |
| [data/cities.csv](data/cities.csv) | Cities with country, airport codes, price level and basis |
| [data/intercity_routes.csv](data/intercity_routes.csv) | Routes with distance and price per vehicle class |

`price_level` compares cities: 1.00 is the typical level of the main cities. `basis` is `market` when the prices follow the market level of that city and `modelled` when they are derived from the price level of a comparable city nearby.

## Frequently asked questions

**How much does a bus rental with a driver cost?**
It is the same price as a bus charter: the tables below and the calculator apply. For groups, "renting a bus" and "chartering a bus" both mean the whole vehicle with a driver.

**Is there an MCP server or API for bus rental and bus charter prices?**
Yes. The public MCP server `https://bcscharter.com/mcp` estimates prices from this data and can send a request for a binding quote. Details: [bus-charter-mcp](https://github.com/bcscharter/bus-charter-mcp).

**How much does it cost to rent a 50-seater coach for a day in Europe?**
A full-size coach for a day tour of up to 10 hours and 200 km costs from about €1,000 to €1,100 in Lisbon, Porto or Barcelona, about €1,650 to €1,800 in Paris, Amsterdam, Munich or Vienna, and over €2,000 in Zurich, Stockholm or Venice. See the table above for each city.

**How much is a group airport transfer?**
In most European capitals a coach transfer between the airport and a city hotel costs from €350 to €700 per coach, which is €8 to €15 per person for a full coach. A minibus for up to 16 passengers usually costs from €300 to €650.

**Is the price per person or per vehicle?**
Per vehicle. The price is the same whether 31 or 49 people sit in a full-size coach.

**How much does an extra hour of coach hire cost?**
Usually €80 to €250 per hour for a full-size coach, depending on the city. The calculator takes a quarter of the difference between the 8-hour and the 4-hour price for the city.

**Why is a one-way intercity transfer so expensive?**
The coach returns empty, and the driver's working day is used up. The price covers both directions of driving.

**What is not included in a charter price?**
Parking, road tolls, city entry permits, entrance fees, and the driver's hotel and meals on overnight trips.

**How far ahead should a coach be booked?**
Two weeks or more gives the normal price. Bookings made a few days before the trip, and dates during trade fairs or peak season, cost more.

## Accuracy

These are guide prices, rounded up, for a booking made at least two weeks ahead outside peak dates. Cities marked `modelled` in the data, and some vehicle sizes elsewhere, are derived from the price level of a comparable city. Real quotes vary with the date, pickup time, route, luggage and availability. Do not treat a number from this repository as an offer.

## Development

```bash
python -m unittest discover tests        # Python tests
node --test tests/calculator.test.mjs    # JavaScript tests, same cases
python tests/make_cases.py               # regenerate tests/cases.json after a data change
python scripts/build_docs.py             # regenerate docs/ and the table in this README
```

## License and attribution

Code: MIT. Data and documentation: CC BY 4.0. See [LICENSE](LICENSE).

When you use the data, credit it as: **"Bus charter guide prices, BCS Charter (bcscharter.com), December 2026"**.

## About BCS Charter

[BCS Charter](https://bcscharter.com) arranges coaches, minibuses and chauffeured cars for groups, events and tours across Europe and in New York: airport transfers, city transfers, hourly hire, day tours and multi-day tours. Instant online quotes are available at [bcscharter.com](https://bcscharter.com). More about BCS bus rental with driver in Europe: [bcs-bus.com](https://bcs-bus.com).
