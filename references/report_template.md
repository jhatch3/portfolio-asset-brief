# Full Deep-Dive Report Template

Use this exact structure. Sections in this order. If a section has no material content, write "No material updates" rather than omitting the section.

The CRITICAL ALERTS section ONLY appears when a hard red flag has been detected (see `risk_flags.md`). Otherwise omit it entirely — do not write "no critical alerts."

---

```
================================================================================
PORTFOLIO ASSET BRIEF: {TICKER} ({FULL_NAME})
Generated: {DATE}
Asset class: {Crypto | Stock}
Network/Exchange: {chain or exchange}
================================================================================

[ONLY IF HARD RED FLAG PRESENT — otherwise omit this entire block]
================================================================================
⚠  CRITICAL ALERT
================================================================================

{One-line summary of the urgent risk in direct language}

{2-3 sentences of context. What happened, when, what's at risk, what's known
vs. unknown. Cite source.}

Source: {primary source URL}

================================================================================


--------------------------------------------------------------------------------
EXECUTIVE SUMMARY
--------------------------------------------------------------------------------

{Two paragraphs. First paragraph: current state, dominant narrative, where
the asset is positioned. Second paragraph: the asymmetric risks and what to
watch in the next 30-90 days. End with the single most important date or
data point.}


--------------------------------------------------------------------------------
1. PRICE ACTION & TECHNICALS
--------------------------------------------------------------------------------

Current price: ${PRICE} (as of {DATE/TIME})
24h change: {±X%}
7d change: {±X%}
30d change: {±X%}
YTD change: {±X%}

Market cap: {value}
24h volume: {value}

Technical context:
{2-4 sentences on price structure, key levels, moving averages, volume
trends, anything notable. No price predictions.}


--------------------------------------------------------------------------------
2. RECENT NEWS & NARRATIVE
--------------------------------------------------------------------------------

The dominant narrative right now: {one sentence}

Last 2 weeks (most actionable):
- [DATE] {Headline} — {1-2 sentence summary}. Source: [N]
- [DATE] {Headline} — {1-2 sentence summary}. Source: [N]
[If nothing material in this window, write: "No material developments in the last 2 weeks."]

Last month (2-4 weeks ago):
- [DATE] {Headline} — {1-2 sentence summary}. Source: [N]
- [DATE] {Headline} — {1-2 sentence summary}. Source: [N]
[If nothing material, write: "No material developments in this window."]

Last 90 days (1-3 months ago, context):
- [DATE] {Headline} — {1-2 sentence summary}. Source: [N]
- [DATE] {Headline} — {1-2 sentence summary}. Source: [N]
[If nothing material, write: "No material developments in this window."]


--------------------------------------------------------------------------------
3. UPCOMING CATALYSTS
--------------------------------------------------------------------------------

Binary catalysts (specific dates, material outcomes):
- [DATE] — {Event}: {what's at stake}. Source: [N]
- [DATE] — {Event}: {what's at stake}. Source: [N]

Ongoing developments (no specific date):
- {Development}: {context}. Source: [N]
- {Development}: {context}. Source: [N]

If none in next 30 days, write: "No major scheduled catalysts in next 30 days."


--------------------------------------------------------------------------------
4. ON-CHAIN / FUNDAMENTALS
--------------------------------------------------------------------------------

[For crypto:]
TVL: {value, % change 30d}
Active addresses: {value, trend}
Transaction count / volume: {value, trend}
Holder distribution: {top 10 wallet %, change}
Developer activity: {commits, releases, trend}
Revenue/fees (if applicable): {value, trend}
Token supply dynamics: {circulating, max, inflation rate}

[For stocks:]
Latest revenue: {value, YoY change}
Latest earnings: {EPS, beat/miss}
Forward guidance: {summary}
Key business metrics: {DAUs, customer count, etc. — sector-specific}
Insider activity (last 90d): {buys/sells, dollar amounts}
Institutional positioning: {notable changes}

Source: [N for each metric]


--------------------------------------------------------------------------------
5. RISK FACTORS
--------------------------------------------------------------------------------

[Hard red flags first if present, then yellow flags, then general risks]

Hard red flags:
{Bulleted list. If none, write "None identified."}

Yellow flags (monitor):
{Bulleted list. If none, write "None identified."}

Structural risks (always-present):
- {Concentration, regulatory exposure, technical dependencies, etc.}
- {Specific to this asset's design}


--------------------------------------------------------------------------------
6. MACRO / SECTOR CONTEXT
--------------------------------------------------------------------------------

Sector positioning: {how the asset is positioned within its category}
Sector flows: {capital flowing into/out of the sector}
Correlation: {to BTC, ETH, SPX, sector peers — note any breakdowns}
Macro overlay: {Fed policy, dollar strength, risk-on/off regime — only if material}


--------------------------------------------------------------------------------
7. SENTIMENT
--------------------------------------------------------------------------------

[For crypto:]
Funding rates: {value, regime — neutral/positive/negative}
Open interest: {value, change 7d}
Long/short ratio: {if available}
Social sentiment: {1-2 sentences on Twitter/Reddit tone}
Stablecoin flows / exchange balances: {if relevant}

[For stocks:]
Analyst consensus: {avg rating, price target, recent revisions}
Short interest: {% of float, change}
Options positioning: {put/call ratio, notable flows}
Institutional sentiment: {hedge fund 13F changes, insider activity}


--------------------------------------------------------------------------------
8. WHAT TO WATCH
--------------------------------------------------------------------------------

Specific dates and triggers in the next 30-90 days:
- [DATE] — {Event}
- [DATE] — {Event}
- {No-date trigger} — {Threshold or signal that would change the picture}

The single most important data point: {one sentence}


--------------------------------------------------------------------------------
SOURCES
--------------------------------------------------------------------------------

[Numbered list, alphabetized by publication name. Format:
[N] {Author/Org}, "{Title}." {Publication}, {Date}. {URL}]


--------------------------------------------------------------------------------
DISCLAIMER
--------------------------------------------------------------------------------

This brief is informational research, not investment advice. Asset prices and
on-chain data change constantly; verify any figure before acting on it. The
brief stays neutral on hold/buy/sell decisions. Hard red flags are flagged
when detected but absence of flags is not a safety signal.

Data current as of {DATE}. Sources cited inline by number.

================================================================================
END OF BRIEF
================================================================================
```
