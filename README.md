# stay-skills

Agent skills for **slow travel**, packaged as a plugin for [Claude Code](https://claude.com/claude-code) and [Codex](https://developers.openai.com/codex): finding a place to *live* for a few weeks or months abroad, not a hotel room for a weekend.

| Skill | What it does |
|---|---|
| [`condo-search`](skills/condo-search/) | Whole apartments for 3 weeks to 3 months on Airbnb and Booking.com. It ranks them on total stay cost and daily-life fit (kitchen, washer, desk, transit), knows local stay-length rules (Thailand 30+ nights, Japan minpaku numbers), and benchmarks hotels. |
| [`monthly-mansion`](skills/monthly-mansion/) | Furnished monthly rentals in Japan (マンスリーマンション). It reads the providers' Japanese price sheets and turns each quote into one total comparable with Airbnb. |

## Install

**Claude Code** (plugin):

```
/plugin marketplace add mouhradBendjillali/stay-skills
/plugin install stay-skills@stay-skills
```

**Codex** (plugin):

```bash
codex plugin marketplace add mouhradBendjillali/stay-skills
```

Then run `codex`, open `/plugins` and install `stay-skills`. Start a new session to use the skills.

**Any agent that reads `SKILL.md` folders** (manual copy):

```bash
git clone https://github.com/mouhradBendjillali/stay-skills
cp -r stay-skills/skills/condo-search stay-skills/skills/monthly-mansion ~/.claude/skills/   # Claude Code
cp -r stay-skills/skills/condo-search stay-skills/skills/monthly-mansion ~/.agents/skills/   # Codex
```

Requires the Playwright MCP server in your agent. The Airbnb MCP server ([`@openbnb/mcp-server-airbnb`](https://github.com/openbnb-org/mcp-server-airbnb)) is optional. `monthly-mansion` reuses files from `condo-search`, so install both.

Then just ask, e.g. *"find me a condo in Ari, Bangkok, for February, ~€1,500/month, with a desk"*. To call a skill directly: `/stay-skills:condo-search` in Claude Code, `$condo-search` in Codex.

## How they were built

- [Part 1: condo-search, and what to do when the Airbnb MCP breaks]({{DEVTO_ARTICLE_1_URL}})
- [Part 2: decoding Japanese monthly-mansion prices]({{DEVTO_ARTICLE_2_URL}})
- [The story: planning an 80-day trip with two Claude Code agents]({{PORTFOLIO_ARTICLE_URL}})

## Scraping

These skills read public Airbnb and Booking.com pages through a browser, at personal scale. Airbnb's `robots.txt` disallows its search path, and the skills ask you before overriding it. They never book, message a host or submit a form.

## License

MIT
