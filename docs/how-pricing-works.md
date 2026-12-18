# How bus charter pricing works

A charter price is the price of one vehicle with its driver for a job, not a price per seat. This page explains what the price is made of, so you can estimate a budget before you ask for a quote. The numbers used by the calculator are in [data/prices.json](../data/prices.json).

## 1. The vehicle is chosen by group size

| Vehicle | Passengers | Typical use |
|---|---:|---|
| Sedan | 1-3 | Private and executive transfers |
| Minivan | 4-7 | Small groups, families, VIP transfers |
| Minibus | 8-16 | Small groups, shuttles |
| Midi coach | 17-30 | Medium groups, city tours |
| Full-size coach | 31-49 | Large groups, conferences, tours |

A group of more than 49 people is split evenly over several vehicles: 80 passengers travel in two coaches, 120 in three. The total is the price of one vehicle multiplied by the number of vehicles.

Luggage matters. A vehicle that seats 7 with hand luggage may only take 5 or 6 passengers with large suitcases, so a group that is close to the limit often needs the next class up.

## 2. The service type sets the basis of the price

| Service | How it is priced |
|---|---|
| Airport transfer | Fixed price, one way, airport to a hotel in the city or back |
| City transfer | Fixed price, one way, point to point inside the city |
| Hourly hire | Price for the hours at disposal, minimum 4 hours |
| Day tour | Fixed price for up to 10 hours and 200 km, then extra hours and kilometres |
| Intercity transfer | By distance, one way, including the empty return run |

A transfer is the cheapest job because the vehicle is busy for an hour or two. An hourly hire keeps the vehicle and driver for the whole period, including waiting time. In many cities a short transfer by coach costs almost as much as a 4-hour hire, because the operator cannot sell those hours twice.

## 3. Time and distance

- **Extra hours.** Each hour beyond the booked period is charged at the vehicle's hourly rate. In this dataset the hourly rate is a quarter of the difference between the 8-hour and the 4-hour price.
- **Distance.** City jobs include normal city mileage. Day tours include 200 km. Longer trips are priced by distance.
- **Empty run.** The vehicle has to come from its depot and return to it. For a one-way intercity transfer the operator drives home empty, and that is in the price. This is why a 300 km one-way transfer costs more than a 300 km round trip on a day tour.

## 4. The city

Prices differ by city because driver wages, fuel, taxes and vehicle supply differ. The dataset gives every city a price level, where 1.00 is the typical level of the main cities. Venice, Basel, Stockholm and New York are well above it. Lisbon, Malaga, Budapest, Athens and Vilnius are well below it. Venice and Florence are expensive for a practical reason as well: coaches pay high city access fees.

## 5. What is included and what is not

Included in the guide prices:

- the vehicle, a professional driver and fuel;
- normal waiting time on an airport pickup;
- taxes that apply to the transport service.

Not included, and charged at cost when they occur:

- parking and coach park fees;
- road tolls, tunnels and ferries;
- city entry permits and low-emission zone fees;
- entrance fees and guides;
- driver accommodation and meals on overnight trips.

## 6. What moves the price up or down

- **Season.** May, June, September and December are busy months in most European cities. Trade fair dates and big events raise prices sharply in the host city.
- **Short notice.** A booking made a few days before the trip costs more, because the choice of free vehicles is small.
- **Night and holidays.** Pickups late at night, on Sundays and on public holidays often carry a surcharge.
- **Multi-day tours.** When one vehicle stays with the group for several days, the price is built from a day rate, the total distance and the driver's hotel nights, and it is usually lower per day than separate bookings.
- **Vehicle standard.** A VIP or executive vehicle costs more than a standard one of the same size.

## 7. Driving time rules

In the EU a coach driver may drive 9 hours a day (10 hours twice a week), must take a 45-minute break after 4.5 hours of driving, and needs 11 hours of daily rest. A day that is longer than these limits needs a second driver or an overnight stop, and that changes the price. This is the most common reason why a "simple" long day trip costs more than expected.

## 8. Worked examples

All numbers are from the December 2026 data.

**45 people, Vienna airport to a city hotel.** One full-size coach. Airport transfer, Vienna, coach: from €450. Per person: about €10.

**30 people, 6 hours at disposal in Munich.** One midi coach. The 4-hour price plus two extra hours: from €1,285.

**80 people, Amsterdam to Brussels, one way.** Two full-size coaches. The route is listed at €1,675 per coach: from €3,350 in total, about €42 per person.

**16 people, day tour from Lisbon, 9 hours and 180 km.** One minibus, within the included 10 hours and 200 km: from €710.

You can reproduce each of these with the calculator:

```
python python/bus_charter_price.py vienna airport_transfer 45
python python/bus_charter_price.py munich hourly_hire 30 --hours 6
python python/bus_charter_price.py amsterdam intercity_transfer 80 --to Brussels
python python/bus_charter_price.py lisbon day_tour 16 --hours 9 --km 180
```

## Guide prices and real quotes

The prices here are guide "from" prices for budgeting. A real quote depends on the exact date, the pickup time, the route, the luggage and what is free on that day. For a binding price use the quote form at [bcscharter.com](https://bcscharter.com).
