---
name: stay-search
description: Use when the user needs accommodation for a trip — a whole apartment for a few weeks or months ("trouve-moi un condo à Bangkok", "un appart pour un mois à Lisbonne", "find me a monthly rental in Mexico City", "je veux tester la vie quotidienne à X"), a hotel, guesthouse or ryokan ("un bel hôtel à Kyoto pour 3 nuits", "un ryokan avec onsen privé"), or a comparison ("compare des logements pour mon séjour", "est-ce qu'un hôtel vaut le coup à ce prix ?"). Asks the type of stay first, searches Airbnb and Booking.com (MCP or Playwright), and ranks options on total stay cost, fit for the trip, cancellation and payment terms (pay now, pay later, pay on site). For furnished monthly rentals in Japan, also use monthly-mansion; for a whole trip, start with trip-brief. Also: "búscame un piso para un mes en Lisboa", "un hotel en Kioto para 3 noches", "1ヶ月住めるアパートを探して", "京都で3泊できるホテル", "帮我找一个月的公寓", "京都住三晚的酒店".
---

# Stay search

Find where to sleep for each stage of a trip, ranked on what matters for *that* stay: for a month-long stay, daily life (kitchen, washer, desk, transit, supermarket); for a few nights, location, comfort and the special thing the user wants (private bath, view, breakfast). Always on the total cost of the stay and on when the money is due — not on nightly rates.

Reply in the user's language.

## Step 1 — Brief (ask only what is missing)

| Field | Default if not given |
|---|---|
| City + dates | required |
| **Type of stay** | ask first: whole apartment, hotel, guesthouse / ryokan / B&B, or "show me both". Default by length: ≥ 3 weeks → apartment, ≤ 1 week → hotel or apartment |
| Guests | 2 adults |
| Budget | ask — as a **monthly** or **total** figure, with currency |
| Must-haves | apartment: kitchen, washer, wifi, AC / heating; hotel: rating floor (8+ or 9+), breakfast or not, room type (twin/double), private bath or onsen if wanted |
| Nice-to-haves | dedicated workspace, gym/pool, balcony, elevator, view, late checkout |
| Animals | travelling with a pet (species, size)? Or must the place be free of animals, the host's included (allergy)? Default: no pet, animals are fine |
| Cash flow | pay now, or lock now and pay later / on site — shapes which offers to favour |
| Neighbourhoods | propose 3–4 from `references/neighborhoods.md` (or research them) and let the user cut |
| Platforms | Airbnb + Booking.com; ask once about loyalty status (Booking Genius level) or card/hotel programmes worth checking |

Before searching, check the dates against the rules below and tell the user if shifting a day or two would save money or keep them legal.

### Stay-length rules

- **28+ nights** unlocks Airbnb's monthly discount on most listings (often 20–50 %). If the stay is 25–27 nights, show the price at 28 too. Booking.com rarely discounts long stays — expect it to lose on stays of a month or more.
- **Thailand:** renting a condo for less than 30 days is generally illegal under the Hotel Act and banned by most condo buildings' rules. Aim for **30+ nights**; flag any listing that says "daily rental" in a condo tower.
- **Japan:** any short-term rental must show a minpaku registration number (or a hotel/ryokan licence) on the listing. No number → drop it. For 1+ month in one city, also run the `monthly-mansion` skill — often cheaper and legally simpler.
- Elsewhere, look up the local short-term-rental rules once (one WebSearch) and mention them only if they constrain the search.

## Step 2 — Search Airbnb (apartments)

For hotels, guesthouses and ryokans, go straight to Step 4 — Booking.com is the main source — and keep Airbnb only for unique stays the user asks about.


Run **one search per neighbourhood** rather than one per city: city-wide results are dominated by tourist areas. Collect ~15 candidates per neighbourhood or stop when results stop being relevant.

**robots.txt.** Airbnb's robots.txt disallows the search path. Scraping it — through the MCP's `ignoreRobotsText: true` or through Playwright — is the **user's** call: ask once, explaining it means reading public pages against Airbnb's stated preference, and remember the answer for the session. If they decline, hand them pre-filled search URLs (below) instead.

Two ways to search; use the MCP if it works, otherwise Playwright. Check the MCP with one search first — its parser breaks whenever Airbnb changes its page (v0.3.0 returned "Failed to parse search results" on every query in Nov 2026).

### A. Airbnb MCP

Tools `airbnb_search` and `airbnb_listing_details` from the `@openbnb/mcp-server-airbnb` server (in Claude Code: `mcp__airbnb__airbnb_search`, `mcp__airbnb__airbnb_listing_details`). Always `propertyType: "entire_home"`, `location: "Ari, Bangkok, Thailand"`. Use `maxPrice` only once you know whether it is per night or total (compare one listing's search price with its details price). Page with `cursor`. When a pet travels, pass `pets: <number>` (in v0.5.0); if the installed version has no such parameter, search with B instead. For an assistance dog, leave it out (see `pet-travel`, Step 5).

### B. Playwright on airbnb.com

Search URL:

```
https://www.airbnb.com/s/<Area>--<City>--<Country>/homes?checkin=YYYY-MM-DD&checkout=YYYY-MM-DD
  &adults=2&room_types[]=Entire%20home%2Fapt
  &amenities[]=8&amenities[]=33&amenities[]=47      # kitchen, washer, dedicated workspace (7 = pool)
  &currency=EUR&locale=fr&price_min=<n>&price_max=<n>
  &pets=1                                           # only when a pet travels (not an assistance dog): keeps listings that allow pets
```

- For 28+ night searches, `price_min`/`price_max` and the card price are **per month** ("… € par mois"); for shorter stays the card shows the **total**.
- Cards showing other dates ("Du 12 janv. au 11 févr.") are *not* available for the requested dates — drop them.
- Extract cards with `browser_evaluate` over `div[data-testid="card-container"]` (dedupe by `/rooms/<id>`; rating "4,89 (231)", "Coup de cœur voyageurs", "Superhôte" are in the card text, normalise whitespace first — prices use narrow no-break spaces) rather than snapshots, which are huge.
- **Real price for the dates:** open `https://www.airbnb.com/rooms/<id>?check_in=YYYY-MM-DD&check_out=YYYY-MM-DD&adults=2&currency=EUR&locale=fr`, wait a few seconds, and read the text around "ARRIVÉE": "1 666 € au total", or for long stays "1 194 € par mois, au lieu de 1 641 €". The cancellation deadline ("Annulation gratuite avant le …") is next to it.
- **Payment options and exact total:** open the checkout page `https://www.airbnb.fr/book/stays/<id>?checkin=YYYY-MM-DD&checkout=YYYY-MM-DD&numberOfAdults=2&guestCurrency=EUR` — it loads logged out. It shows the exact total, the cancellation terms ("Les 30 premières nuits ne sont pas remboursables"), and when money leaves the account: "Payer 0 € maintenant / … à payer le 12 févr." (pay later), or for 28+ nights "Paiements au mois — À régler aujourd'hui X € / Débité le … Y €". "Ces dates ne sont plus disponibles" means booked. On listings with several units ("Choisir un appartement"), the checkout page prices a default unit, so read the per-unit totals on the listing page as well.

## Step 3 — Shortlist and inspect

Drop listings with < 10 reviews or rating < 4.6, unless the user is fine with new listings. Then inspect the top ~8 per city **with the dates** (MCP `airbnb_listing_details` or the listing page) and check:

- **Price, normalised.** Compute the **total for the stay** (nightly × nights + cleaning + service fee + taxes) and the **monthly equivalent** (total ÷ nights × 30). Never compare a nightly rate with a total. If details and search disagree, trust details and say so.
- **Must-haves** present in amenities — washer inside the unit vs "laundry in building" matters.
- **Animals** — a pet travelling, or a place that must be free of animals: apply the stay checks of `pet-travel` (Step 5).
- **Workspace / wifi speed** if the user works remotely (look for a speed test in the description or photos).
- **Location for daily life:** walking distance to a metro/train station, a supermarket, a market or food street. Use the description, the map area, and reviews.
- **Reviews:** read the recent ones for noise, construction, AC, hot water, building rules, host responsiveness, and stays of 2+ weeks specifically.
- **Payment:** what is paid at booking, what is charged later and on which date, and what is paid on site (from the checkout page above; on Booking, "Aucun prépaiement requis - Payez sur place" in the room table).
- **Long-stay policy:** cancellation policy and deadline, electricity billed separately (common in Thailand — note the per-unit rate if given), deposit.

## Step 4 — Booking.com (hotels, and a comparison for apartments)

For a hotel, guesthouse or ryokan stay, this is the main search: same brief, rating floor from Step 1, room type, board, and the special feature (private onsen, view) as a filter you check in the room table. For apartment stays, run it unless the user only wants Airbnb. Two purposes:

1. **Apartments on Booking** — some aparthotels and serviced apartments are only there, and short stays (≤ 2 weeks, common in Japan) can be cheaper than Airbnb once Airbnb's fees are in.
2. **Hotel benchmark** — the user often asks "is a hotel worth it at this price?". Price 3–5 well-rated hotels for the same dates so the answer is a number, not an opinion.

**Animals.** Hotels, guesthouses and ryokans skip Step 3, so apply the stay checks of `pet-travel` (Step 5) here, before ranking. With a pet (an assistance dog has its own rule there), use the "Pets allowed" filter, read the "Pets" line of the property's house rules, and add the fee (often per pet and per night) to the total. If the place must be free of animals, drop properties that allow pets. An option whose pet rule you could not read does not go in the top 3 without saying so.

How to search, filter and read prices is in `references/booking.md`. Keep the same bar as Airbnb (rating 8.5+/10 for apartments; let the user choose 8+ or 9+ for hotels) and the same normalisation: total for the stay, then /month. For hotels, note what the price lacks (kitchen, washer, desk, m²) and what it adds (breakfast, daily cleaning, flexible cancellation). If the user has a card or loyalty programme with partner hotels (e.g. Amex Fine Hotels + Resorts), list the partner hotels in the city and their current offer, but price them on Booking as a reference — the programme's own booking site needs the user's login.

## Step 5 — Report

Per city, one table sorted by best overall fit (not cheapest), with the platform as a column:

| # | Stay | Platform | Neighbourhood | Total for the stay | /month | Rating (reviews) | Kitchen | Washer | Desk | Transit | Cancellation | Payment | Link |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

For hotels, guesthouses and ryokans, replace Kitchen / Washer / Desk with **Room** (type, m²), **Meals** (breakfast, dinner) and **Feature** (private onsen, view…), and drop /month. Translate the headers into the user's language.

Then **top 3 with one line each on why** (and the one thing to check with the host before booking — e.g. "electricity billed separately", "shared washer"). If hotels were benchmarked, add one line: "comparable hotels rated 8/10+: €X for the stay (+Y% vs the top pick), no kitchen". End with what the search did *not* cover (other platforms, neighbourhoods skipped).

Always give direct links. Never book or contact a host on the user's behalf.

If the user wants to keep the result, save it where they want it (a Markdown file, a Notion page, …) — ask once if they haven't said.

## Housekeeping

Playwright writes snapshots and console logs to `.playwright-mcp/` in the current directory. Delete it when done if you are inside a repo, and close the browser.
