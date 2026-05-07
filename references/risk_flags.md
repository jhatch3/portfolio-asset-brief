# Risk Flags Catalog

The skill MUST scan for these patterns on every run. Hard red flags trigger the CRITICAL ALERT block; yellow flags get a note in the RISK FACTORS section but don't trigger the alarm.

## HARD RED FLAGS (loud alarm — top of report, red border on dashboard card)

### Security incidents
- Active exploit, hack, or smart contract drain in the last 30 days
- Bridge exploit affecting the asset's bridged supply
- Oracle manipulation attack
- Validator/sequencer compromise
- Private key compromise (treasury, multisig, deployer)

### Solvency / liquidity
- Stablecoin depeg event (>2% sustained, or >5% intraday)
- Major exchange announcing insolvency or pause on withdrawals affecting the asset
- Protocol bad debt exceeding insurance fund
- Bridge or wrapped asset losing peg vs. native

### Legal / regulatory
- Criminal indictment of founder, CEO, or core team
- SEC enforcement action (Wells Notice, formal complaint, settlement)
- DOJ investigation made public
- Court ruling that materially changes asset's legal status
- Sanctions designation (OFAC)

### Listing / access
- Tier-1 exchange announcing delisting (Binance, Coinbase, Kraken, OKX)
- Major custody provider dropping support
- Major payment processor or fiat onramp dropping the asset

### Governance / control
- Hostile governance takeover proposal with quorum likely
- Founder/lead dev departure mid-controversy
- Sudden contract ownership transfer to unknown address
- Multisig signer changes without explanation

### Rug indicators (for newer/smaller tokens)
- Liquidity pool removal >50%
- Social channels going dark or being deleted
- Sudden, unexplained large insider wallet outflows to mixers/CEXes
- Audit contracts not matching deployed contracts
- Team wallets dumping into thin order books

## YELLOW FLAGS (note in risk section, no alarm)

### Supply & unlocks
- Token unlock >5% of circulating supply in next 30 days
- Cliff vesting event approaching
- Treasury sale program announced

### Concentration
- Top 10 wallets control >50% of supply (and growing)
- Single CEX holds >25% of float
- Whale accumulation/distribution patterns above baseline

### Technical / operational
- Audit findings still open (not yet remediated)
- Network downtime/outages in last 90 days
- Bridge or oracle dependency on a known-fragile component

### Regulatory (pending, not yet ruling)
- Pending SEC decision with binary outcome
- Active class-action lawsuit
- Jurisdiction-specific bans being debated (e.g., proposed legislation)

### Macro / sector
- Sector-wide outflows accelerating
- Correlation breakdown vs. BTC/ETH (could indicate idiosyncratic stress)
- Fed/rate decision in next 14 days that could move risk assets

## Scan procedure

For every brief:

1. Run query: `<TICKER> exploit hack security incident`
2. Run query: `<TICKER> SEC regulatory ruling lawsuit`
3. Check date on every hit — only the last 30 days counts as "active"
4. If ANY hard red flag matches, the report opens with a CRITICAL ALERT block
5. Yellow flags get listed in RISK FACTORS but don't change the alarm state

## Language for hard red flags

Use direct, unambiguous language:
- ✅ "An active exploit was reported on [DATE]. The protocol's TVL dropped from $X to $Y. See [source]."
- ✅ "Coinbase announced delisting of [TICKER] effective [DATE]."
- ✅ "The DOJ filed an indictment against [founder] on [DATE]."

Do NOT soften urgent risks:
- ❌ "Some have raised concerns about a possible incident..."
- ❌ "There are rumors of regulatory action..."
- ❌ "A minor security event occurred..."

If something is uncertain, say so explicitly: "Unconfirmed reports of [X] are circulating; primary source not yet available."
