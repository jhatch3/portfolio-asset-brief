# Dashboard Widget Template

The dashboard is a single SVG widget rendered via `visualize:show_widget`. Use this exact structure every time. Determinism comes from the same 4 cards in the same positions.

## Layout

2×2 grid of cards:

```
┌──────────────────────┬──────────────────────┐
│ PRICE & MOMENTUM     │ NARRATIVE & NEWS     │
│ (top-left)           │ (top-right)          │
├──────────────────────┼──────────────────────┤
│ CATALYSTS            │ RISK FLAGS           │
│ (bottom-left)        │ (bottom-right)       │
└──────────────────────┴──────────────────────┘
```

Order is fixed: PRICE → NARRATIVE → CATALYSTS → RISKS, reading left-to-right top-to-bottom.

## Card 1: PRICE & MOMENTUM (top-left)

Contents:
- Asset name + ticker as card header
- Current price (large, prominent)
- 24h change with up/down arrow + color (green/red)
- 7d change
- 30d change
- One-line technical context (e.g., "Trading near 50-day MA, RSI 58")

Always cite the date/time of the price snapshot at the bottom in small text.

## Card 2: NARRATIVE & NEWS (top-right)

Contents:
- 3-5 terse bullets covering the dominant narrative
- Each bullet = one key story or development
- Lead with the freshest material first
- Date-stamp each bullet ("[3d ago]", "[Apr 28]")

## Card 3: CATALYSTS (bottom-left)

Contents:
- 3-5 upcoming events that could move the asset
- Format: `[DATE] — [event description]`
- Mark binary catalysts (BIN) vs. ongoing trends (ONG)
- If no catalysts identified, say "No major scheduled catalysts in next 30 days"

## Card 4: RISK FLAGS (bottom-right)

Contents depend on whether hard red flags exist:

**If hard red flag detected:**
- Card border: red (#dc2626 or similar)
- Header: "⚠ CRITICAL RISK"
- Lead with the red flag, single line, direct
- Then list 2-3 yellow flags below

**If only yellow flags:**
- Card border: amber/yellow
- Header: "⚠ Risks to monitor"
- 3-5 yellow flag bullets

**If no notable risks:**
- Card border: neutral
- Header: "Risk Flags"
- "No active red or yellow flags identified."

## Visual styling rules

- Use CSS variables for colors (load via `visualize:read_me` with module `mockup`)
- Card backgrounds: subtle, distinguishable from page background
- Typography: monospace for numbers (price, percentages), sans-serif for prose
- Up/down indicators: green for positive, red for negative — same conventions every run
- Critical risk red: distinct from negative-price red (use border + icon, not just text color)
- Card padding: consistent across all 4 cards

## SVG dimensions

- Default desktop: 700×420 viewBox
- Mobile: 380×600 viewBox (cards stack vertically on narrow screens)
- Pass appropriate platform to `visualize:read_me` when loading

## What NOT to put on the dashboard

- Long paragraphs (those go in the 2-paragraph summary below the widget)
- Source URLs (those go in the .txt file)
- Buy/sell recommendations
- Speculation about price targets
- Anything that would require the user to scroll or expand
