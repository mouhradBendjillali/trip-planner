---
name: monthly-mansion
description: Use when the user wants a furnished monthly rental in Japan — "cherche une monthly mansion à Tokyo", "un appart meublé pour 5 semaines à Osaka", "monthly apartment Tokyo", "マンスリーマンション", or a stay-search stay in Japan of about 1 month or more. Browses the monthly-mansion and furnished-apartment providers (Playwright), decodes Japanese pricing (daily rates, cleaning, contract and utility fees) into a total stay cost, and compares with Airbnb and Booking.com (via stay-search). Also: "un piso amueblado por meses en Tokio", "东京月租公寓", "東京で1ヶ月借りられる部屋".
---

# Monthly mansion (Japan)

"Monthly mansions" (マンスリーマンション) are furnished apartments rented by the month — appliances, bedding, wifi and utilities included or flat-rated, no key money, no guarantor. For stays of 1–3 months they are often cheaper and legally simpler than Airbnb, but their prices are split into many lines and often quoted per day, so the job is mostly **finding units and turning each quote into one total**.

Reply in the user's language.

## Step 1 — Brief

Same as `stay-search` (city, dates, guests, budget, must-haves, neighbourhoods — see `../stay-search/references/neighborhoods.md` for Tokyo). Add:

- **Size:** ask for a minimum m² (two people: 25 m²+ is comfortable).
- **Bed:** double/semi-double vs two singles vs futon.
- **Language:** can the user handle a Japanese-only booking (forms, phone calls)? If not, keep to English-supporting providers.

## Step 2 — Search providers

Providers and their quirks are in `references/providers.md`. Pick 3–5 that match the language constraint and the area, and browse them with the Playwright MCP browser tools (in Claude Code: `mcp__plugin_playwright_playwright__*`): set area, dates and occupancy, open each candidate, and collect the full price breakdown.

The list ages — if a site is down or has changed hands, do one WebSearch for replacements and update `providers.md`.

On Japanese-only sites, the useful filters and labels:

| Japanese | Meaning |
|---|---|
| 家具家電付き | furnished with appliances |
| 最短契約期間 / 最短◯日 | minimum contract length |
| 賃料 / 日額 / 月額 | rent / daily rate / monthly rate |
| 管理費・共益費 | management / common-area fee |
| 光熱費 (水道光熱費) | utilities, often a flat daily rate |
| 清掃費 / 退去清掃費 | cleaning fee (usually at move-out) |
| 契約手数料 / 事務手数料 | contract / admin fee |
| 寝具 / リネン | bedding / linen (sometimes extra) |
| 2名入居可 / 二人入居可 | two occupants allowed (often +fee) |
| インターネット無料 / Wi-Fi | internet included |
| 駅徒歩◯分 | ◯ minutes' walk to station |
| ◯K / ◯DK / ◯LDK, ◯㎡ | layout and size |

## Step 3 — Normalise the price

For each unit, compute the **total for the stay**:

```
rent (daily × nights, or monthly prorated)
+ management/common fee
+ utilities (flat daily × nights, or estimate)
+ cleaning fee
+ contract/admin fee
+ bedding/linen, second-occupant surcharge, insurance if mandatory
= total  →  also show /month (total ÷ nights × 30) and in the user's currency
```

Watch for:
- Rates that drop by tier (30+, 60+, 90+ days) — show the tier the stay falls in, and the saving if the stay crossed the next tier.
- "Campaign" prices that only apply to some dates.
- Payment terms: most require full prepayment by bank transfer or card before check-in; note it.
- Requirements for foreigners: passport, sometimes a Japanese phone number or emergency contact in Japan. Flag any provider that needs one the user does not have.

## Step 4 — Compare and report

Use the same table as `stay-search`, adding **m²**, **layout** and **provider**. If the user also wants Airbnb or Booking.com results, run `stay-search` for the same dates and merge everything into one table sorted by fit, with the platform as a column.

Top 3 with one line each on why, and what to ask the provider before booking. Never submit a booking form or an inquiry on the user's behalf.

Be honest about fit: monthly mansions win for **one city, one month or more**. If the user's plan is 1–2 weeks per city, say so and lean on `stay-search` instead. Cheap units are often small and basic — show m² and point to the photos when the user asked for a certain standing.

If the user wants to keep the result, save it where they want it (a Markdown file, a Notion page, …) — ask once if they haven't said.

Playwright writes snapshots to `.playwright-mcp/` in the current directory — delete it when done if you are inside a repo.
