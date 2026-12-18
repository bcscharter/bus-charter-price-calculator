// Bus charter price calculator (JavaScript, no dependencies).
// Same logic and data as python/bus_charter_price.py. Prices: guide "from" prices in EUR
// published by BCS Charter (https://bcscharter.com). Estimates for budgeting, not binding quotes.
//
//   import { estimate } from './bus-charter-price.mjs';
//   estimate({ city: 'vienna', service: 'airport_transfer', passengers: 45 });
//
// Command line: node bus-charter-price.mjs vienna airport_transfer 45 [--hours 6] [--km 210] [--to Brussels]
import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';

export const SERVICES = ['airport_transfer', 'city_transfer', 'hourly_hire', 'day_tour', 'intercity_transfer'];
const MIN_HIRE_HOURS = 4, DAY_TOUR_HOURS = 10, DAY_TOUR_KM = 200;

let cache = null;
export function loadData() {
  if (!cache) cache = JSON.parse(readFileSync(new URL('../data/prices.json', import.meta.url), 'utf8'));
  return cache;
}

export function findCity(name, data = loadData()) {
  const slug = name.trim().toLowerCase().split(/\s+/).join('-');
  if (data.cities[slug]) return slug;
  const code = name.trim().toUpperCase();
  for (const [s, c] of Object.entries(data.cities)) {
    if (c.airports.includes(code) || c.name.toLowerCase() === name.trim().toLowerCase()) return s;
  }
  throw new Error(`Unknown city: ${name}. See data/cities.csv for the list.`);
}

// One vehicle up to 49 passengers; bigger groups are split evenly over several vehicles.
export function vehiclesFor(passengers, data = loadData()) {
  if (!(passengers >= 1)) throw new Error('passengers must be at least 1');
  const classes = data.vehicle_classes;
  const biggest = Math.max(...Object.values(classes).map((c) => c.passengers_max));
  const count = Math.ceil(passengers / biggest);
  const perVehicle = Math.ceil(passengers / count);
  for (const [key, c] of Object.entries(classes)) {
    if (c.passengers_min <= perVehicle && perVehicle <= c.passengers_max) return { vehicle: key, count };
  }
  throw new Error('no vehicle class for this group size');
}

const roundUp = (v, step = 5) => Math.ceil(Number(v.toFixed(6)) / step) * step;
const num = (h) => String(Number(h));

export function estimate({ city, service, passengers, hours = null, distanceKm = null, destination = null }, data = loadData()) {
  if (!SERVICES.includes(service)) throw new Error(`Unknown service: ${service}. Use one of: ${SERVICES.join(', ')}`);
  const slug = findCity(city, data);
  const c = data.cities[slug];
  const { vehicle, count } = vehiclesFor(Math.trunc(passengers), data);
  const p = Object.fromEntries(Object.entries(c.prices).map(([s, v]) => [s, v[vehicle]]));
  const extraHour = (p.hourly_8h - p.hourly_4h) / 4;
  const perKm = data.per_km_eur[vehicle] * c.price_level;
  const notes = [];
  let price;

  if (service === 'airport_transfer' || service === 'city_transfer') {
    price = p[service];
  } else if (service === 'hourly_hire') {
    let h = hours == null ? MIN_HIRE_HOURS : Number(hours);
    if (h < MIN_HIRE_HOURS) {
      notes.push(`Minimum hire is ${MIN_HIRE_HOURS} hours; priced as ${MIN_HIRE_HOURS} hours.`);
      h = MIN_HIRE_HOURS;
    }
    price = p.hourly_4h + (h - 4) * extraHour;
    notes.push(`${num(h)} hours at disposal inside the city area.`);
  } else if (service === 'day_tour') {
    const h = hours == null ? DAY_TOUR_HOURS : Number(hours);
    const km = distanceKm == null ? DAY_TOUR_KM : Number(distanceKm);
    price = p.day_tour_10h + Math.max(0, h - DAY_TOUR_HOURS) * extraHour + Math.max(0, km - DAY_TOUR_KM) * perKm * 0.5;
    notes.push(`Includes up to ${DAY_TOUR_HOURS} hours and ${DAY_TOUR_KM} km; extra hours and km are added.`);
  } else {
    price = null;
    if (destination) {
      const r = data.intercity_routes.find((x) => x.from === slug && x.to.toLowerCase() === destination.trim().toLowerCase());
      if (r) {
        price = r.prices[vehicle];
        distanceKm = r.distance_km;
        notes.push('Listed route: table price.');
      }
    }
    if (price == null) {
      if (distanceKm == null) throw new Error('intercity_transfer needs distanceKm (or a listed destination)');
      price = Math.max(p.hourly_4h, Number(distanceKm) * perKm);
      notes.push('Estimated from the distance; the per-km rate allows for the empty return run.');
    }
  }

  const perVehicle = roundUp(price);
  if (count > 1) notes.push(`Group split over ${count} vehicles.`);
  return {
    city: c.name,
    country: c.country,
    service,
    passengers: Math.trunc(passengers),
    vehicle_class: vehicle,
    vehicle_name: data.vehicle_classes[vehicle].name,
    vehicles: count,
    price_per_vehicle_eur: perVehicle,
    price_from_eur: perVehicle * count,
    currency: 'EUR',
    distance_km: distanceKm,
    notes,
    disclaimer: 'Guide price for budgeting. Parking, tolls, entrance fees and driver accommodation are not included. '
      + 'Get a binding quote at https://bcscharter.com',
  };
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [city, service, pax, ...rest] = process.argv.slice(2);
  if (!city || !service || !pax) {
    console.error('Usage: node bus-charter-price.mjs <city> <service> <passengers> [--hours N] [--km N] [--to City]');
    process.exit(2);
  }
  const opt = (k) => (rest.includes(k) ? rest[rest.indexOf(k) + 1] : null);
  const r = estimate({ city, service, passengers: Number(pax), hours: opt('--hours'), distanceKm: opt('--km'), destination: opt('--to') });
  const v = r.vehicles > 1 ? `${r.vehicles} x ${r.vehicle_name}` : r.vehicle_name;
  console.log(`${r.city}, ${r.service}, ${r.passengers} passengers: from EUR ${r.price_from_eur} (${v})`);
  for (const n of r.notes) console.log('  - ' + n);
}
