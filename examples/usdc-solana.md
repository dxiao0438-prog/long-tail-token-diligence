# Token due-diligence memo

Generated: 2026-12-11 17:57 UTC | Source: CoinGecko Pro API (Analyst plan) | Network: Solana

## Subject: Solana mint `EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v`

Endpoint: `GET /onchain/networks/solana/tokens/{address}` -> HTTP 200
- Name / symbol: USD Coin / USDC
- Price (onchain): $1.00
- 24h change (onchain): not returned
- FDV: $8,476,919,914.95
- Market cap: $69,625,529,696.90
- Total supply: 8484620697244494.0

Endpoint: `GET /onchain/networks/solana/tokens/{address}/pools` -> HTTP 200
- Pools returned: 20
  - Stellar / USDC — liquidity $1,813,350,144.27, 24h volume $4,524,113.16, DEX Raydium Clmm
  - MONERO / USDC — liquidity $804,731,115.46, 24h volume $8,390,239.07, DEX Raydium Clmm
  - Stellar / USDC — liquidity $1,836,154,754.47, 24h volume $3,510,973.06, DEX Raydium Clmm
- Largest pool liquidity: $5,916,619,688.73

Endpoint: `GET /onchain/networks/solana/tokens/{address}/top_holders` -> HTTP 200
- Top 10 holders own: 41.60% of supply
- Largest holder: 20.38%
  - #1 7VHUFJ…4BmE — 20.3793% ($1,727,533,479.92, label: none)
  - #2 H8BgJg…5hss — 9.231% ($782,507,645.52, label: none)
  - #3 4Dg89g…3xvi — 2.4536% ($207,987,107.77, label: none)

Endpoint: `GET /coins/solana/contract/{address}` -> HTTP 200
- Cross-check price: $1.00
- Cross-check 24h change: -0.01%
- Cross-check market cap: $69,534,376,808.00

## Verdict: PASS

- Reason: meets the basic liquidity / activity checks in this memo.
- Rules applied: liquidity < $10,000 or 0 pools -> AVOID; top 10 holders >= 80% -> AVOID; 24h move > 50% or liquidity < $100,000 or top 10 holders >= 50% or largest holder >= 30% -> REVIEW; otherwise PASS.
- This memo is a data summary, not investment advice. Re-run before any trade; prices and liquidity move fast.

Data: CoinGecko API. Attribution: "Data provided by CoinGecko" — see https://brand.coingecko.com
