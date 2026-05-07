# Research Query Templates

These are the canonical query sets. Run them in order. Determinism comes from running the same searches every time, not from improvising.

## Crypto asset queries

Substitute `<TICKER>` with the asset's ticker. For tokens with very common name collisions (e.g., "ATOM"), use `<TICKER> <full_name>` for the first 2-3 queries.

1. **Current narrative**: `<TICKER> price news today`
2. **Supply pressure**: `<TICKER> tokenomics unlock schedule`
3. **Positive catalysts**: `<TICKER> upgrade roadmap 2026`
4. **Urgent security scan**: `<TICKER> exploit hack security incident`
5. **Regulatory exposure**: `<TICKER> SEC regulatory ruling lawsuit`
6. **On-chain fundamentals**: `<TICKER> TVL holders on-chain activity`
7. **Positioning/sentiment**: `<TICKER> funding rate open interest perpetual`
8. **Price snapshot**: `<TICKER> price USD <today's date>`

## Crypto asset class context (run once per session, not per ticker)

If the asset is in a specific category, also run ONE category query:
- L1: `Layer 1 blockchain news 2026`
- L2: `Ethereum L2 rollup news 2026`
- DeFi: `DeFi sector news TVL 2026`
- Stablecoin: `stablecoin regulation depeg 2026`
- Meme: `memecoin market sentiment 2026`
- RWA: `real world assets tokenization 2026`
- AI tokens: `AI crypto sector 2026`
- DePIN: `DePIN network news 2026`

## Stock queries

Substitute `<TICKER>` with the stock symbol.

1. **Current state**: `<TICKER> stock price news`
2. **Earnings/guidance**: `<TICKER> earnings guidance latest quarter`
3. **Catalysts**: `<TICKER> upcoming product launch event`
4. **Analyst sentiment**: `<TICKER> analyst rating upgrade downgrade`
5. **Filings/insider**: `<TICKER> SEC filing 8-K insider selling`
6. **Sector context**: `<TICKER> sector competitor news 2026`
7. **Price snapshot**: `<TICKER> stock price <today's date>`

## When to deviate from the template

Only deviate when:
1. A query returns a hard red flag (exploit, indictment, etc.) — pivot to investigate that thread before continuing
2. The user explicitly asks for a specific angle ("just tell me about the upcoming Pectra upgrade")
3. The asset is so niche that generic queries return no results — then use the project name + specific platform (e.g., "[token] Discord announcement")

In all other cases, run the full template. Skipping queries to save time defeats the determinism goal.
