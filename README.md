# Portfolio Asset Brief

A Claude Skill that generates a deterministic, neutral investor brief for a single asset (crypto-first, stocks supported) covering price, news, catalysts, fundamentals, risks, macro context, and sentiment.

Drop in any ticker — `HYPE`, `SOL`, `ETH`, `AAPL` — and the skill produces:

1. **A 4-card dashboard** (price, narrative, catalysts, risk flags)
2. **A 2-paragraph narrative summary** (current state + asymmetric risks)
3. **A full deep-dive `.txt` report** with 11 sections, time-bucketed news, and numbered sources

The skill stays neutral on hold/buy/sell decisions but loudly flags urgent risks (active exploits, depegs, indictments, major exchange delistings, rug indicators).

## Install

1. Download [`portfolio-asset-brief.skill`](./portfolio-asset-brief.skill) (right-click → Save Link As)
2. In Claude, go to **Settings → Skills**
3. Click **Upload skill** and select the `.skill` file
4. Done — start a new chat and ask: *"give me a brief on SOL"* or *"what's going on with my ETH position"*

## What it does

### Triggers automatically on
- A ticker plus a request for a brief, writeup, rundown, or research
- Portfolio-context phrases: *"my SOL position"*, *"I'm holding ETH"*, *"ARB in my bag"*
- Questions like *"should I be worried about [TICKER]"*

### What you get every time
- **Dashboard widget** — Price & Momentum / Narrative & News / Catalysts / Risk Flags
- **2-paragraph narrative** — current state + what to watch in the next 30-90 days
- **Full `.txt` report** with 11 fixed sections, alphabetized sources, time-bucketed news (last 2 weeks / last month / last 90 days)

### Risk handling
- **Hard red flags** (exploits, depegs, indictments, tier-1 delistings, rug indicators in last 30 days) → red-bordered card + critical alert at top of report
- **Yellow flags** (pending regulatory decisions, large unlocks, audit findings) → noted in report without alarm
- **No flags** → neutral card

### Determinism
The skill uses fixed search query templates, a fixed source priority hierarchy, a fixed report structure, and a Python script that alphabetizes sources and stamps generation dates. Two runs on the same date produce structurally identical output — only the underlying facts differ as markets move.

## Repository contents

```
portfolio-asset-brief/
├── SKILL.md                          # Main skill instructions
├── portfolio-asset-brief.skill       # Installable bundle (drop into Claude)
├── references/
│   ├── research_queries.md           # Fixed search queries per asset class
│   ├── source_directory.md           # Trusted sources by tier
│   ├── risk_flags.md                 # Red/yellow flag catalog
│   ├── dashboard_template.md         # Widget layout
│   └── report_template.md            # 11-section .txt structure
└── scripts/
    └── finalize_brief.py             # Sorts citations, stamps dates, validates
```

## Limitations

- Not investment advice. The skill is informational research only.
- Web search results vary by run — the *facts* shift as markets move; the *structure and sources* stay consistent.
- Hard red flag scan looks back 30 days. Older incidents are noted as structural risks but don't trigger alerts.
- Stock support is solid but crypto is the primary use case.

## Roadmap ideas (not built)

- Portfolio-wide weekly digest skill (run brief across a watchlist)
- Catalyst-only calendar skill
- Stale-price detection (flag when one source disagrees with consensus by >15-20%)

## License

MIT — use it, fork it, modify it. Attribution appreciated but not required.

## Issues

Found a bug, want a new section, have a source recommendation? Open an issue.
