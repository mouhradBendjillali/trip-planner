# trip-brief

An agent skill for [Claude Code](https://claude.com/claude-code) and Codex that **starts a trip plan**: one short intake, an itinerary proposal, then accommodation ([`stay-search`](../stay-search/)) and flights ([`flight-search`](../flight-search/)), assembled into one trip page.

> Part of [trip-planner](https://github.com/mouhradBendjillali/trip-planner).

## What it does

1. **Intake**, asking only what is missing: travellers, home city, destinations, dates and flexibility, budget level, type of stay, flight preferences (layovers, night flights, bags, airlines), remote-work time zone and days off, visas and seasons, cards and cash flow, and where to keep the plan.
2. **Itinerary**: order and length of each stage, checked against stay-length rules, seasons and work hours. Prices both directions of a multi-city trip before fixing the order.
3. **Search**: runs `stay-search` per stage and `flight-search` per leg, collecting for each option the total, what is paid now, later (and when) or on site, and the free-cancellation deadline.
4. **Trip page** (Notion, Markdown or chat): itinerary, flights, stays, budget, what is left to pay, a **payment calendar**, and a booking to-do ordered by what can be locked for free first.
5. **Follow-up**: re-checks prices and availability, marks bookings, updates the budget.

It never books, pays or contacts anyone.
