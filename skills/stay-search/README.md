# stay-search

An agent skill for [Claude Code](https://claude.com/claude-code) and Codex that finds **where to stay** on each stage of a trip. It asks the type of stay first (whole apartment, hotel, guesthouse or ryokan) and ranks options on what matters for that stay: for a few weeks or months, daily life (total cost, kitchen, washer, desk, transit, supermarket); for a few nights, location, comfort and the feature you want (private onsen, view, breakfast). Every option comes with its cancellation deadline and **when the money is due**: at booking, later on a given date, or on site.

> Part of [trip-planner](https://github.com/mouhradBendjillali/trip-planner). For a whole trip, start with [`trip-brief`](../trip-brief/); for monthly rentals in Japan, add [`monthly-mansion`](../monthly-mansion/).

## What it does

1. **Brief.** Asks only for what is missing: city, dates, **type of stay**, guests, budget (monthly or total), must-haves, cash flow (pay now or later), neighbourhoods. It suggests neighbourhoods from `references/neighborhoods.md` and lets you cut the list.
2. **Checks the dates against stay-length rules** before searching:
   - 28+ nights unlocks Airbnb's monthly discount. If you're at 25–27 nights, it also shows the 28-night price.
   - **Thailand:** condo rentals under 30 days are generally illegal, so it aims for 30+ nights.
   - **Japan:** a listing must show a minpaku registration number or a hotel licence, or it is dropped.
3. **Searches Airbnb one neighbourhood at a time** (city-wide results are dominated by tourist areas). It filters on entire home + kitchen + washer + dedicated workspace. It uses the Airbnb MCP server when it works, and Playwright on airbnb.com when it doesn't.
4. **Shortlists and inspects** listings with 10+ reviews and a rating of 4.6+. For each one it computes the **total for your dates** and the **monthly equivalent**, so you never compare a nightly rate with a total. It also checks the in-unit washer, workspace and wifi, transit, recent reviews, the cancellation deadline and extra electricity billing.
5. **Compares with Booking.com** for two things:
   - apartments only listed there, often cheaper for stays of 2 weeks or less;
   - a **hotel benchmark**: 3–5 hotels rated 8+ or 9+ for the same dates, so "is a hotel worth it?" gets a number.

   If you have card or loyalty partner hotels (e.g. Amex Fine Hotels + Resorts), it lists them with their current offer.
6. **Reports** one table per city with a platform column, sorted by fit rather than by price. The top 3 each come with the one question to ask the host before booking, plus what the search did *not* cover.

It never books and never contacts a host.

## Requirements

- Claude Code or Codex.
- The **Playwright MCP server**, needed for Booking.com and as the Airbnb fallback.
- Optional: the Airbnb MCP server [`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb). Its parser breaks whenever Airbnb changes its page; v0.3.0 was broken in November 2026, so the skill checks it with one search and switches to Playwright if it fails.

## Install

Install the [trip-planner plugin](https://github.com/mouhradBendjillali/trip-planner#install) (Claude Code or Codex), or copy the skill folders by hand:

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/stay-search ~/.claude/skills/   # or ~/.agents/skills/ for Codex
```

Then ask your agent something like *"find me a condo in Ari, Bangkok, 9 Jan – 20 Feb, around €1,500/month, with a desk"*, or invoke it directly with `/trip-planner:stay-search` (Claude Code) or `$stay-search` (Codex).

## Files

| File | Role |
|---|---|
| `SKILL.md` | The workflow Claude follows. |
| `references/neighborhoods.md` | Starter neighbourhoods for Bangkok and Tokyo (transit line, feel). Add your own cities. |
| `references/booking.md` | How to drive Booking.com with Playwright: search URL and filters, card and room-table selectors, pitfalls. |

## A note on scraping

Airbnb's `robots.txt` disallows the search path. The MCP server respects it by default. Overriding it (`ignoreRobotsText`) or browsing with Playwright is **your** decision: the skill asks once and does not decide for you. Keep volumes personal-scale; this is a personal search assistant, not a crawler.

## Limits

- Airbnb and Booking.com only. Local agencies, Facebook groups and the programme sites of card or loyalty partners (they need your login) are not searched.
- Booking prices are shown logged out, so Genius discounts are not included.
- Prices change daily. Treat the report as a snapshot and re-check before booking.
- Neighbourhood notes are starting points, not rankings.

## License

MIT
