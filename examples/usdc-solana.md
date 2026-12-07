# Token due-diligence memo

Generated: 2026-12-07 00:37 UTC | Source: CoinGecko Pro API (Analyst plan) | Network: Solana

## Subject: Solana mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`

Endpoint: `GET /onchain/networks/solana/tokens/{address}` -> HTTP 200
- Name / symbol: USD Coin / USDC
- Price (onchain): $1.00
- 24h change (onchain): not returned
- FDV: $8,194,652,684.13
- Market cap: $68,907,035,084.32
- Total supply: 8187348413749230.0

Endpoint: `GET /onchain/networks/solana/tokens/{address}/pools` -> HTTP 200
- Pools returned: 20
  - ACR / USDC — liquidity $2,758,688,345.54, 24h volume $3,141,496.40, DEX not returned
  - MONERO / USDC — liquidity $5,921,557,499.04, 24h volume $783,037.08, DEX not returned
  - LTCCOIN / USDC — liquidity $3,390,869,964.52, 24h volume $1,007,504.08, DEX not returned
- Largest pool liquidity: $5,921,557,499.04

Endpoint: `GET /onchain/networks/solana/tokens/{address}/top_holders` -> HTTP 200
- Top 10 holders own: 39.83% of supply
- Largest holder: 21.00%
  - #1 7VHUFJ…4BmE — 21.0026% ($1,721,093,527.46, label: none)
  - #2 H8BgJg…5hss — 6.618% ($542,322,838.32, label: none)
  - #3 8Vkgsa…RaJD — 2.4253% ($198,743,568.14, label: none)

Endpoint: `GET /coins/solana/contract/{address}` -> HTTP 200
- Cross-check price: $1.00
- Cross-check 24h change: +0.01%
- Cross-check market cap: $68,855,393,650.00

## Verdict: PASS

- Reason: meets the basic liquidity / activity checks in this memo.
- Rules applied: liquidity < $10,000 or 0 pools -> AVOID; top 10 holders >= 80% -> AVOID; 24h move > 50% or liquidity < $100,000 or top 10 holders >= 50% or largest holder >= 30% -> REVIEW; otherwise PASS.
- This memo is a data summary, not investment advice. Re-run before any trade; prices and liquidity move fast.

Data: CoinGecko API. Attribution: "Data provided by CoinGecko" — see https://brand.coingecko.com
