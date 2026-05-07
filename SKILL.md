---
name: portfolio-asset-brief
description: "Generate a deterministic investor brief for a single asset the user holds in their portfolio, primarily cryptocurrencies (BTC, ETH, SOL, tokens) but also stocks. Use this skill whenever the user provides a ticker symbol or asset name and asks for a brief, writeup, rundown, research, or 'what's going on with my position'. Always trigger when a ticker appears alongside portfolio-related language like 'my SOL position', 'I'm holding ETH', or 'ARB in my bag'. The skill produces a 4-card dashboard plus a 2-paragraph narrative summary in chat, with a full deep-dive report written to a .txt file. The skill stays neutral on hold/buy/sell decisions but loudly flags urgent risks like exploits, rug indicators, delistings, depegs, or governance attacks."
---

# Portfolio Asset Brief

Produces an investor-focused brief on a single asset (crypto-first, stocks supported) covering price action, news, catalysts, fundamentals, risks, macro context, and sentiment.

## When to use this skill

Trigger on any of these patterns:
- User provides a ticker and asks for a writeup, brief, rundown, or research
- User mentions holding an asset ("my SOL," "I'm in ETH," "what's going on with my ARB position")
- User asks "should I be worried about [TICKER]" or "anything I should know about [TICKER]"
- User pastes a contract address or token name with no further context

If the asset isn't immediately clear, ask once for the ticker. Don't ask the user to specify which network unless ambiguity is genuinely blocking (e.g., a token that exists on multiple chains with different fundamentals).

## Output structure

The skill produces three deliverables in this order:

1. **Four dashboard cards in chat** — rendered using the `visualize:show_widget` tool as a single SVG/HTML widget. Cards are: PRICE & MOMENTUM, NARRATIVE & NEWS, CATALYSTS, RISK FLAGS.
2. **Two-paragraph narrative summary in chat** — first paragraph synthesizes the current state, second paragraph covers the asymmetric risks and what to watch.
3. **Full deep-dive .txt file** in `/mnt/user-data/outputs/` covering all 7 sections with citations.

Always produce all three. The cards alone aren't enough; the .txt alone is too much friction for a quick check.

## Workflow

### Step 1: Identify and disambiguate the asset

If user gave a clear ticker (BTC, ETH, AAPL), proceed. If ambiguous (e.g., "ATOM" could be Cosmos or a less-known token; "ARB" is Arbitrum but also a stock ticker), state the assumption explicitly: "Assuming you mean Arbitrum (ARB) — let me know if you meant something else."

For crypto, capture: full name, network(s), category (L1, L2, DeFi, meme, infrastructure, RWA, etc.), CoinGecko/CMC slug if obvious.

For stocks, capture: full company name, exchange, sector.

### Step 2: Run the standard research pass

Use the **fixed search query template** in `references/research_queries.md`. Same queries every time = same coverage every time.

Crypto query template (substitute `<TICKER>`):
1. `<TICKER> price news today` (current narrative)
2. `<TICKER> tokenomics unlock schedule` (supply pressure)
3. `<TICKER> upgrade roadmap 2026` (positive catalysts)
4. `<TICKER> exploit hack security` (urgent risk scan)
5. `<TICKER> SEC regulatory ruling` (regulatory exposure)
6. `<TICKER> TVL holders on-chain` (fundamentals)
7. `<TICKER> funding rate open interest` (positioning/sentiment)

Stock query template (substitute `<TICKER>`):
1. `<TICKER> stock price news`
2. `<TICKER> earnings guidance`
3. `<TICKER> upcoming catalysts product launch`
4. `<TICKER> analyst rating downgrade`
5. `<TICKER> SEC filing 8-K`
6. `<TICKER> sector competitor news`

For both: also do one targeted **price fetch** via web search to get a current price and 24h/7d/30d change. Always cite the date of the price.

**Source priority** (see `references/source_directory.md`):
- Crypto: CoinGecko/CoinMarketCap, project's official blog, Messari, The Block, CoinDesk, Cointelegraph, on-chain explorers (Etherscan, Solscan, Dune dashboards), DefiLlama
- Stocks: Company IR pages, Yahoo Finance, Bloomberg, Reuters, CNBC, SEC EDGAR
- Avoid: pump-and-dump newsletters, anonymous Twitter alpha accounts, low-quality SEO sites

### Step 3: Run the urgent risk scan

This is mandatory and runs separately from general research. Search for these patterns and surface ANY hit prominently in the RISK FLAGS card and at the top of the .txt report:

**Hard red flags (loud alarm):**
- Active exploit, hack, or smart contract drain in last 30 days
- Bridge or protocol exploit affecting the asset
- Major exchange delisting announcement
- Stablecoin depeg event (if asset is a stablecoin or backed by one)
- Founder/team departure, especially CEO or lead dev
- Criminal indictment or major regulatory enforcement action
- Rug pull indicators: liquidity removal, contract ownership transfer, social channels going dark
- Governance attack or hostile takeover proposal
- Sudden, unexplained large insider/treasury wallet outflows

**Yellow flags (note but don't alarm):**
- Pending SEC/regulatory decision with binary outcome
- Large token unlock in next 30 days (>5% of circulating supply)
- Concentrated whale activity that isn't yet abnormal
- Audit findings still being remediated

If a hard red flag exists, the RISK FLAGS card uses the alarm color (red border, ⚠ prefix) and the .txt report opens with a CRITICAL ALERT block before the executive summary. Do not bury urgent risks in the body.

### Step 4: Generate the dashboard widget

Read `references/dashboard_template.md` for the exact widget layout and styling. The widget is a single SVG with 4 cards in a 2×2 grid:

```
┌─────────────────┬─────────────────┐
│ PRICE & MOMENT. │ NARRATIVE & NEWS│
├─────────────────┼─────────────────┤
│ CATALYSTS       │ RISK FLAGS      │
└─────────────────┴─────────────────┘
```

Each card gets ~3-5 bullets, terse, scannable. The PRICE card includes the current price and 24h/7d/30d % change with up/down arrows. The RISK FLAGS card uses red color for hard red flags and amber for yellow flags.

Render the widget using `visualize:show_widget`. Call `visualize:read_me` first with module `mockup` if you haven't already this session.

### Step 5: Write the 2-paragraph summary

Below the widget in chat, write exactly two paragraphs:

- **Paragraph 1 — Current state**: where the asset is now, the dominant narrative, key recent moves, current positioning. Plain prose, no bullets.
- **Paragraph 2 — Asymmetric risks & what to watch**: the things that could materially move the position in the next 30-90 days, both ways. End with the single most important data point or date to watch.

Keep both paragraphs tight (4-6 sentences each). No hedge-everything language ("could go up or down depending on factors"). State what's actually happening and what to watch.

### Step 6: Write the full deep-dive .txt file

Use the template in `references/report_template.md`. Sections in this fixed order:

1. CRITICAL ALERTS (only if hard red flag exists; omit otherwise)
2. EXECUTIVE SUMMARY
3. PRICE ACTION & TECHNICALS
4. RECENT NEWS & NARRATIVE — split into three time buckets in this exact order:
   - "Last 2 weeks (most actionable)"
   - "Last month (2-4 weeks ago)"
   - "Last 90 days (1-3 months ago, context)"
   Always include all three buckets. If a bucket has no material developments, write "No material developments in this window." rather than omitting it. This bucketing is intentional — it lets the reader see what's fresh vs. what's context at a glance.
5. UPCOMING CATALYSTS
6. ON-CHAIN / FUNDAMENTALS
7. RISK FACTORS
8. MACRO / SECTOR CONTEXT
9. SENTIMENT
10. WHAT TO WATCH (bulleted list of dates and triggers)
11. SOURCES (numbered list with URLs)

Save to `/mnt/user-data/outputs/{TICKER}_brief_{YYYY-MM-DD}.txt` and present via `present_files`.

## Neutrality rules

The skill does NOT recommend hold, buy, sell, or position size. Phrasing to avoid:
- ❌ "You should hold/sell/reduce"
- ❌ "This is a buy" / "I'd take profits here"
- ❌ "The risk-reward is favorable"

Phrasing to use:
- ✅ "Here's what's happening"
- ✅ "The bull case is X, the bear case is Y"
- ✅ "The next major catalyst is [date]"
- ✅ "If [event] happens, that materially changes the picture"

Exception: hard red flags get loud, direct language. "An active exploit was reported on [date]. Funds at risk. See [source]." Do not soften urgent security or solvency risks.

## Determinism rules

- Always run the same query template per asset class
- Always produce dashboard → 2-paragraph summary → .txt in that order
- Always use the same 4 card layout in the same positions
- Always use the same 11-section order in the .txt
- Always cite dates on price/volume figures
- Always alphabetize sources in the SOURCES section

## Files in this skill

- `SKILL.md` — this file
- `references/research_queries.md` — fixed search query templates
- `references/source_directory.md` — known good sources by asset class
- `references/dashboard_template.md` — exact widget layout and styling rules
- `references/report_template.md` — fixed structure for the full .txt deep-dive
- `references/risk_flags.md` — comprehensive red/yellow flag catalog
