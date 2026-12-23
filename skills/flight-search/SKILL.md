---
name: flight-search
description: Use when the user wants flights for a trip — "trouve-moi un vol Paris → Tokyo", "quels vols pour mon tour d'Asie", "cheapest way to get to Bangkok in January", "multi-city Madrid → Bangkok, Tokyo → Madrid", "quand réserver mes billets ?", "surveille le prix de ce vol". Asks the home city and flight preferences (direct or layovers, night flights, bags, cabin, airlines, budget, dates and flexibility), suggests routings from there (direction of a multi-city trip, open-jaw, multi-city vs one-ways), converts times to the user's work time zone, checks Kiwi and Google Flights, advises when to book, and can track prices daily with alerts. For a whole trip, start with trip-brief. Also: "búscame un vuelo Madrid → Tokio", "¿cuándo reservar los billetes?", "東京行きの航空券を探して", "いつ予約するのがいい？", "帮我找去东京的机票", "什么时候订机票最便宜".
---

# Flight search

Find the flights for each leg of a trip from the user's home city, matched to how they like to fly and to their constraints, then help them decide when to book.

Reply in the user's language. Never book, pay or hold a fare on the user's behalf.

## Step 1 — Brief (ask only what is missing)

| Field | Default if not given |
|---|---|
| **Home city / airport** | required — every suggestion starts from here (and nearby airports within ~2 h) |
| Legs | from the trip plan, or ask: one-way, return, multi-city |
| Dates | fixed or flexible (± days per leg); fixed points (event, visa limit, last day off, each traveller's insurance or visa limit from `trip-brief`); a companion starting from another city gets their own legs |
| Travellers | 2 adults; ages if children |
| **Layovers** | direct only / ≤ N hours / long layover welcome to visit a city; airports or countries to avoid |
| **Times** | night flights OK? earliest departure, latest arrival |
| Cabin and comfort | economy; extra-legroom seats on long legs? |
| Bags | 1 checked bag per person |
| Pet | none; if one travels: species, weight with carrier, carrier size, cabin or hold |
| Airlines | preferred / avoided airlines or alliance (oneworld, Star Alliance, SkyTeam); loyalty programmes to credit |
| Budget | total for flights, or a ceiling per leg |
| **Work** | remote work time zone and hours, days off available — to flag flights that eat a workday |
| Cash flow | pay now, or prefer fares that can be held or changed |

## Step 2 — Suggest routings

Before pricing every leg, think like a travel agent:

- **Direction of a multi-city trip.** For A → B … → C → A, price both directions of the long-haul pair (fly into the far end and back from the near one, and the reverse). One direction is often much cheaper.
- **Multi-city ticket vs separate one-ways.** Price the long-haul legs as one multi-city ticket on the airline's site and as separate one-ways; multi-city is often cheaper and easier to change. Flag self-transfer itineraries (separate tickets, missed connection = your problem).
- **Open-jaw: entry and exit cities.** In the far country, price each plausible entry and exit city (e.g. Tokyo, Osaka, Fukuoka). Entry can cost the same everywhere while exit differs by hundreds.
- **Home airport and alternatives.** Check nearby airports and hubs the user can reach cheaply (e.g. a low-cost hop to a hub with better long-haul fares), but count the extra night, train and risk.
- **Layovers.** Respect the user's maximum; propose a long layover only if they like stopovers. Warn about connections under ~1 h 15 for long-haul, and night connections. The same flight time can have a different connection on another date (1 h 15 one day, 50 min the next): check it per date, and for a short one say what the next onward flight is and what a miss would cost (a day of work, a night).
- **Work time zone.** Convert every departure and arrival into the user's working time zone (mind DST changes during the trip). Say which flights fall inside work hours or require a day off, and which ones land in time to work the next day. When the choice depends on someone else (a manager), present scenarios.
- **Night departures (00:00–03:00).** State them as "night of Wed to Thu", give the hotel checkout date (the evening before), and warn the user to pick the later calendar date when booking.

## Step 3 — Search and price

Use both sources; their prices differ. Before settling a leg, scan ±3–5 days around it: prices have cliffs (a return can jump by hundreds from one day to the next). When the cheapest day is a workday, express the saving against the day off it costs.

- **Kiwi** — the `search-flight` tool of the Kiwi.com MCP server (`https://mcp.kiwi.com`; in Claude Code: `mcp__kiwi-com-flight-search__search-flight`). Good for wide searches: flexible dates (`departureDateFlexDays`), time windows (`dtime_from`/`dtime_to`), layover length (`stopover_from`/`stopover_to`, `max_sector_stopovers`), airlines (`select_airlines`), bags (`adults_hold_bags`), `allow_self_transfer: false` for protected connections. Dates are `dd/mm/yyyy`. Prices vary by 30–40 € between two calls and include occasional outliers — never decide on one Kiwi reading. Details in `references/kiwi.md`.
- **Google Flights** (browser, Playwright MCP) — closer to the airline's own price, and gives the "typical price" range and whether today's price is low, typical or high. URL patterns and parsing in `references/google-flights.md`.
- **The airline's site** — the price that counts. Airline and meta-search sites often block automated browsing; don't try to work around it. Give the user the **number to beat** (the sum of the one-ways found) and the manual steps to compare multi-city vs one-ways there.

When the user filters on full-service airlines, still show the cheapest nonstop low-cost option once, **with bags added**, as an explicit trade-off (same route and hour, e.g. 387 € vs 716 € for two).

When a pet travels, the airline's pet policy is a filter, not a detail: apply the flight checks of `pet-travel` (Step 4) and report the pet fee and the booking step for each option.

For each leg report: flights (numbers, local times, work-time-zone times if relevant), duration, layovers, price for all travellers, bags included, fare class if known, and where to book.

## Step 4 — When to book

There is no price history to download; reason from what is visible:

- Google's typical range: a price in the bottom third is a good moment to book.
- Time to departure: within ~2 months prices tend to rise; 4+ months out, there is usually time unless it is peak season (holidays, cherry blossom, Golden Week, Ramadan/Eid, summer).
- Direct routes with one flight a day rise quickly as seats sell.
- The "best day of the week to book" is a myth — do not suggest waiting for a weekday.

Give one line per leg: book now / within N weeks / wait for a decision, and why.

## Step 5 — Track prices (optional)

If the user wants to wait, offer the tracker in `scripts/` (stdlib Python, no API key): it queries Kiwi for the exact flights in a `routes.json`, appends to `prices.csv`, and notifies when a price drops below its lowest reading. Setup, scheduling (launchd on macOS, cron on Linux) and the routes format are in `references/price-tracker.md`. Ask before installing a scheduled job. Cross-check any alert on Google Flights before the user acts on it. Remove a leg from `routes.json` once it is booked.

## Step 6 — Booking checklist

Before the user pays, remind them to check: names exactly as on passports, proof of onward travel if they enter a country on a one-way ticket (check that country's rule), totals compared **without** paid seats (seat fees hide inside the ticket price), checked bags included, change and refund rules of the fare class, seat choice (extra legroom only where it matters, usually the longest leg), loyalty numbers for each traveller (miles go to the traveller's own account), and paying with the card that carries their travel insurance. Once booked, record flight numbers, price paid and fare class in the trip page.
