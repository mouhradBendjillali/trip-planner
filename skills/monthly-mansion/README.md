# monthly-mansion

An agent skill for [Claude Code](https://claude.com/claude-code) and Codex for **furnished monthly rentals in Japan**, the *monthly mansions* (マンスリーマンション). It browses the providers, reads their Japanese price sheets, and turns each quote into **one total for your stay**, so units can be compared with each other and with Airbnb.

> Part of [trip-planner](https://github.com/mouhradBendjillali/trip-planner). Uses [`stay-search`](../stay-search/) for the brief, the Tokyo neighbourhoods and the Airbnb comparison.

## Why a skill for this

Monthly mansions are furnished, have no key money and need no guarantor. For a month or more in one city, they are often cheaper and legally simpler than short-term rentals. But a quote is split into many lines:

- a daily or monthly rent;
- a management fee;
- utilities, often a flat daily rate;
- a cleaning fee at move-out;
- a contract fee;
- bedding;
- a second-occupant surcharge.

All of it is in Japanese, and the rates drop by tier (30, 60, 90 days). The hard part is turning those lines into one comparable number.

## What it does

1. **Brief.** Same as `stay-search`, plus a minimum m² (25 m²+ is comfortable for two), the bed type, and whether you can handle a Japanese-only booking.
2. **Searches 3–5 providers** with Playwright, picked from `references/providers.md` to match your language constraint and area. The provider list covers:
   - English-friendly providers: Sakura House, Tokyo Furnished, PLAZA HOMES, and others;
   - Japanese-only operators: TOKYO MONTHLY21, Leopalace21, and others.
3. **Decodes the labels** with a built-in glossary (家具家電付き, 最短契約期間, 管理費, 光熱費, 清掃費, 契約手数料, 2名入居可, 駅徒歩◯分, 1K/1LDK…).
4. **Normalises the price:** rent + fees + utilities + cleaning + contract + extras = total, then shows the /month figure and the price in your currency. It flags the rate tier you fall in, campaign prices limited to some dates, prepayment terms, and requirements for foreigners, such as a Japanese phone number or an emergency contact.
5. **Reports** in the `stay-search` table, with m², layout and provider columns. Airbnb results can be merged into the same table.

It never submits a booking form or an inquiry.

## Requirements

- Claude Code or Codex, with the Playwright MCP server.
- `stay-search` installed next to it (shared brief and Tokyo neighbourhoods).

## Install

Install the [trip-planner plugin](https://github.com/mouhradBendjillali/trip-planner#install) (Claude Code or Codex), or copy the skill folders by hand:

```bash
git clone https://github.com/mouhradBendjillali/trip-planner
cp -r trip-planner/skills/stay-search trip-planner/skills/monthly-mansion ~/.claude/skills/   # or ~/.agents/skills/ for Codex
```

Then ask your agent for something like *"a furnished apartment in Tokyo for 5 weeks from 14 March, 2 people, 30 m² minimum"*, or run `/trip-planner:monthly-mansion` (Claude Code) or `$monthly-mansion` (Codex).

## Files

| File | Role |
|---|---|
| `SKILL.md` | Workflow, Japanese label glossary, price formula. |
| `references/providers.md` | Providers and where their listings actually live (URLs and page quirks, checked November 2026). |

## Limits

- Provider sites change; the skill is told to look for replacements and update `providers.md` when one disappears.
- Availability shown online is often "now". For dates months ahead, open the unit's calendar or ask the provider.
- Cheaper is not always better: many units are small and basic. Look at the m² and the photos.
- Best for **one city, one month or more**. For 1–2 weeks per city, Airbnb usually wins.

## License

MIT
