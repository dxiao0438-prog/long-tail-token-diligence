# Token due-diligence memo

Generated: 2026-12-11 17:57 UTC | Source: CoinGecko Pro API (Analyst plan) | Network: Solana

## Subject: Solana mint `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263`

Endpoint: `GET /onchain/networks/solana/tokens/{address}` -> HTTP 200
- Name / symbol: Bonk / Bonk
- Price (onchain): $0.000001886
- 24h change (onchain): not returned
- FDV: $165,977,371.49
- Market cap: $165,977,371.49
- Total supply: 8799425380374413531.0

Endpoint: `GET /onchain/networks/solana/tokens/{address}/pools` -> HTTP 200
- Pools returned: 20
  - Bonk / SOL — liquidity $181,484.65, 24h volume $159,283.92, DEX Orca
  - Bonk / USDC — liquidity $190,554.14, 24h volume $127,372.32, DEX Meteora
  - Bonk / USDC — liquidity $57,286.80, 24h volume $37,010.24, DEX Zerofi
- Largest pool liquidity: $190,554.14

Endpoint: `GET /onchain/networks/solana/tokens/{address}/top_holders` -> HTTP 200
- Top 10 holders own: 40.40% of supply
- Largest holder: 10.62%
  - #1 51yZyD…QU5j — 10.6207% ($17,645,587.63, label: none)
  - #2 9WzDXw…AWWM — 9.4858% ($15,760,021.45, label: Wallet 3)
  - #3 5Lncei…YzA7 — 6.0996% ($10,134,074.34, label: none)

Endpoint: `GET /coins/solana/contract/{address}` -> HTTP 200
- Cross-check price: $0.00000189
- Cross-check 24h change: +0.61%
- Cross-check market cap: $165,902,538.00

## Verdict: PASS

- Reason: meets the basic liquidity / activity checks in this memo.
- Rules applied: liquidity < $10,000 or 0 pools -> AVOID; top 10 holders >= 80% -> AVOID; 24h move > 50% or liquidity < $100,000 or top 10 holders >= 50% or largest holder >= 30% -> REVIEW; otherwise PASS.
- This memo is a data summary, not investment advice. Re-run before any trade; prices and liquidity move fast.

Data: CoinGecko API. Attribution: "Data provided by CoinGecko" — see https://brand.coingecko.com
