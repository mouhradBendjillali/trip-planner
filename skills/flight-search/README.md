# flight-search

An agent skill for [Claude Code](https://claude.com/claude-code) and Codex that finds the **flights for each leg of a trip** from your home city, matched to how you like to fly, and helps you decide **when to book**.

> Part of [trip-planner](https://github.com/mouhradBendjillali/trip-planner). For a whole trip, start with [`trip-brief`](../trip-brief/).

## What it does

1. **Brief**: home city/airport, legs and dates (with flexibility), travellers, layovers (direct, max hours, long stopover welcome), night flights, cabin, bags, airlines/alliances and loyalty, budget, remote-work time zone, cash flow.
2. **Routing suggestions**: both directions of a multi-city trip, multi-city ticket vs one-ways, nearby airports and hubs, connection risks.
3. **Work time zone**: converts every flight to your working hours (DST included) and flags flights that eat a workday.
4. **Search** on Kiwi (MCP) and Google Flights (browser), with Google's typical price range; the airline's site stays the reference for paying.
5. **When to book**: one recommendation per leg, from the typical range, time to departure and season.
6. **Price tracker** (optional): `scripts/track.py` + `scripts/run.sh` follow exact flights several times a day and notify you when a price drops below its lowest reading.

## Requirements

- Claude Code or Codex.
- The Kiwi.com MCP server (`https://mcp.kiwi.com`, no key) and the Playwright MCP server.
- Python 3 for the tracker (standard library only).

It never books, pays or holds a fare.
