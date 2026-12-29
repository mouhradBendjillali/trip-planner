# trip-planner

**English** · [Français](README.fr.md) · [Español](README.es.md) · [日本語](README.ja.md) · [中文](README.zh-CN.md)

Agent skills to **plan a trip end to end**, packaged as a plugin for [Claude Code](https://claude.com/claude-code) and [Codex](https://developers.openai.com/codex): a short intake, the right place to stay at each stage, flights from your home city that fit how you like to fly and your working hours, and one trip page with the budget and a calendar of when each payment is due.

| Skill | What it does |
|---|---|
| [`trip-brief`](skills/trip-brief/) | Start here. Intake (home city, dates, budget, work hours, stay and flight preferences, cash flow), itinerary proposal, then runs the two skills below and assembles the trip page. |
| [`stay-search`](skills/stay-search/) | Accommodation on Airbnb and Booking.com. Asks the type of stay first (apartment, hotel, guesthouse/ryokan), knows local stay-length rules, benchmarks hotels, and reports cancellation and payment terms (pay now, later, on site). |
| [`flight-search`](skills/flight-search/) | Flights from your home city: routing suggestions (trip direction, multi-city vs one-ways), layover and night-flight preferences, work-time-zone check, Kiwi + Google Flights, when to book, and a price tracker with drop alerts. |
| [`monthly-mansion`](skills/monthly-mansion/) | Furnished monthly rentals in Japan (マンスリーマンション): reads the providers' Japanese price sheets and turns each quote into one total. |
| [`pet-travel`](skills/pet-travel/) | Travelling with an animal: entry rules from official sources, a dated preparation timeline, airline pet policies, pet-friendly stays and the total cost. |

## Install

**Claude Code** (plugin):

```
/plugin marketplace add mouhradBendjillali/trip-planner
/plugin install trip-planner@trip-planner
```

**Codex** (plugin):

```bash
codex plugin marketplace add mouhradBendjillali/trip-planner
```

Then run `codex`, open `/plugins` and install `trip-planner`. Start a new session to use the skills.

**Any agent that reads `SKILL.md` folders** (manual copy):

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/* ~/.claude/skills/   # Claude Code
cp -r trip-planner/skills/* ~/.agents/skills/   # Codex
```

Requires the Playwright MCP server; `flight-search` also uses the Kiwi.com MCP server (`https://mcp.kiwi.com`, no key). The Airbnb MCP server ([`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb)) is optional. The skills reference each other, so install them together.

Then just ask, e.g. *"help me plan 6 weeks in Japan in March from Paris, mid-range budget, I work on London hours"*, or a single part: *"find me a condo in Ari, Bangkok, for February, ~€1,500/month, with a desk"*. To call a skill directly: `/trip-planner:trip-brief` in Claude Code, `$trip-brief` in Codex.

## Languages

The skills reply in the language you write in. Their trigger phrases cover English, French, Spanish, Japanese and Chinese; other languages work too, the agent just matches on meaning. Contributions of translations and trigger phrases are welcome.

## Scraping

These skills read public Airbnb and Booking.com pages through a browser, at personal scale. Airbnb's `robots.txt` disallows its search path, and the skills ask you before overriding it. They never book, message a host or submit a form.

## Contributing

Issues and pull requests are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first; security problems go through [SECURITY.md](SECURITY.md).

## License

MIT
