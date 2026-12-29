---
name: trip-brief
description: Use when the user starts planning a trip or wants a whole trip organised — "aide-moi à planifier mon voyage", "on part 3 mois en Asie", "plan a 2-week trip to Japan", "organise mon tour du monde", "je veux préparer mon voyage de A à Z" — or asks for both flights and accommodation at once. Runs a short intake (travellers, home city, dates, budget, work constraints, stay and flight preferences, cash flow), proposes an itinerary, then hands off to stay-search and flight-search and assembles one trip page with itinerary, flights, stays, budget and payment calendar. Also in Spanish, Japanese and Chinese: "ayúdame a planificar mi viaje", "organiza mi viaje a Japón", "旅行の計画を手伝って", "日本旅行のプランを立てて", "帮我规划旅行", "安排一次去日本的行程".
---

# Trip brief

Turn "I want to go to X" into a complete, bookable plan: one intake, then accommodation (`stay-search`) and flights (`flight-search`), then one trip page the user can keep.

Reply in the user's language. Never book, pay or contact anyone on the user's behalf.

## Step 1 — Intake (ask only what is missing)

Ask in one message, grouped, with defaults the user can accept. Skip anything the user already said.

| Topic | Questions | Default |
|---|---|---|
| **Travellers** | How many, ages (children change fares and room types), names only if useful later. Does everyone leave from the same city and on the same dates? A companion starting elsewhere needs their own positioning flights | 2 adults, same start |
| **Home** | City / airport they leave from and come back to — it drives every flight suggestion | required |
| **Destinations** | Fixed list, a region to explore, or "suggest" | required |
| **Dates** | Fixed or flexible (± days), total length, fixed points (an event, a wedding, a visa limit) | required |
| **Budget** | Total or per item (flights / stays / daily spend), and a level: budget, comfort, high-end | ask |
| **Accommodation** | Type: whole apartment, hotel, guesthouse/ryokan, mix by stage. Must-haves (kitchen, washer, desk, private bath, breakfast…) | by length: ≥ 3 weeks → apartment, shorter → hotel or apartment |
| **Flights** | Direct only or layovers OK (max hours, long layover to visit a city), night flights OK, cabin, checked bags, airlines or alliances to prefer/avoid, loyalty programmes | economy, 1 checked bag, layovers ≤ 4 h |
| **Work** | Remote work during the trip? Which time zone and hours, which days off are available | no |
| **Constraints** | Per traveller: nationality (visas, length-of-stay rules) and the maximum trip length their travel insurance covers (often 90 days, counted from leaving home; card insurance may also require the trip to start and end in the country of residence). For everyone: religious or cultural periods (Ramadan, Golden Week, cherry blossom, monsoon), mobility | — |
| **Animals** | Is a pet travelling (species, weight, carrier size, cabin or hold, assistance animal)? And the other way round: must the stays be free of animals (allergy, fear), including the host's own? | no pet; animals at the stay are fine |
| **Money** | Cards and programmes (fees abroad, travel insurance tied to the card, points), and cash flow: book everything now, or lock prices now and pay later | ask |
| **Output** | Where to keep the plan: a Notion page, a Markdown file, or just the conversation | ask once |

## Step 2 — Shape the itinerary

Before searching, propose the order and length of each stage and say why:

- **Direction matters.** Check both directions for multi-city trips: flying into the far end and back from the near one (or the reverse) often changes the long-haul price a lot. Ask `flight-search` for the two long-haul options before fixing the order.
- **Stay-length rules** (from `stay-search`): 28+ nights for monthly discounts, 30+ nights for condos in Thailand, minpaku numbers in Japan, 90-day visa-free limits (Schengen, UK, Japan, Thailand rules differ — check the user's nationality once).
- **An animal travels?** Run `pet-travel` Steps 1 to 3 only (brief, entry rules, timeline) before fixing any date: entry rules and waiting periods (often months) decide whether and when the trip is possible. Its flight and stay checks wait for Step 3 below, once the itinerary is agreed.
- **Seasons and events** at each stage (prices, closures, crowds, fasting hours).
- **Work time zones.** If the user works remotely, convert their working hours into each stage's local time and flag travel days that collide with work. Present options as scenarios (e.g. "manager OK with a shifted day" vs "travel only outside work hours") when a decision belongs to someone else.

Give a table: stage, dates, nights, why this order. Let the user adjust before Step 3.

## Step 3 — Accommodation and flights

- Run `stay-search` for each stage with the agreed dates, type, budget and the animal answers. For Japan stays of a month or more in one city, `stay-search` also runs `monthly-mansion`.
- Run `flight-search` for every leg (home → first stage, between stages, last stage → home) with the flight preferences from Step 1.
- If an animal travels, `pet-travel` gives the preparation timeline and the pet filters that both searches apply.
- They can run in either order; if the user has two agent sessions, one can do flights and the other stays, sharing one trip page as the source of truth.

Always collect, for every option: **total price**, **what is paid at booking**, **what is charged later and when**, **what is paid on site**, and the **free-cancellation deadline**.

## Step 4 — Trip page

Assemble one page (Notion, Markdown or chat, as chosen):

1. **Summary** — travellers, dates, nights, last price check date.
2. **Itinerary** — stage, dates, nights, chosen stay / flight, status (✅ booked, 🟡 chosen, ⏸️ waiting on a decision).
3. **Flights** — each leg with flight numbers, local times (and work time zone if relevant), price, bags, status.
4. **Stays** — chosen option plus 2–3 alternatives per stage, with links.
5. **Budget** — flights, stays, extras not covered (local transport, food, activities, insurance, fees).
6. **What is left to book and pay** — one table, then a **payment calendar** (date → item → amount), so the user sees when money leaves the account.
7. **To do** — booking order by priority: first what can be locked for free (pay later, free cancellation), then what prices are rising on, then the rest.

Update the page whenever prices or decisions change, and say what changed.

## Step 5 — Follow-up

- Prices and availability move: favourite listings get booked within days in high season. Offer to re-check the shortlist before the user pays, and to track flight prices (`flight-search` has a tracker).
- When something is booked, mark it ✅ with the price paid, stop tracking it, and update the budget.
- Leave insurance, money and paperwork (visas, card coverage questions) as explicit to-dos with the questions to ask, rather than answering from memory.
