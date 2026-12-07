# Token due-diligence memo

Generated: 2026-12-07 00:37 UTC | Source: CoinGecko Pro API (Analyst plan) | Network: Solana

## Subject: Solana mint `DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263`

Endpoint: `GET /onchain/networks/solana/tokens/{address}` -> HTTP 200
- Name / symbol: Bonk / Bonk
- Price (onchain): $0.00
- 24h change (onchain): not returned
- FDV: $165,959,683.36
- Market cap: $165,959,683.35
- Total supply: 8799426270863178260.0

Endpoint: `GET /onchain/networks/solana/tokens/{address}/pools` -> HTTP 200
- Pools returned: 20
  - Bonk / SOL — liquidity $185,432.67, 24h volume $215,581.08, DEX not returned
  - Bonk / USDC — liquidity $183,653.49, 24h volume $192,670.34, DEX not returned
  - Bonk / USDC — liquidity $60,723.01, 24h volume $163,518.94, DEX not returned
- Largest pool liquidity: $185,432.67

Endpoint: `GET /onchain/networks/solana/tokens/{address}/top_holders` -> HTTP 200
- Top 10 holders own: 40.77% of supply
- Largest holder: 10.40%
  - #1 51yZyD…QU5j — 10.3951% ($17,238,772.22, label: none)
  - #2 9WzDXw…AWWM — 9.4858% ($15,730,798.81, label: Wallet 3)
  - #3 5Lncei…YzA7 — 6.0354% ($10,008,792.64, label: none)

Endpoint: `GET /coins/solana/contract/{address}` -> HTTP 200
- Cross-check price: $0.00
- Cross-check 24h change: +6.39%
- Cross-check market cap: $166,026,498.00

## Verdict: PASS

- Reason: meets the basic liquidity / activity checks in this memo.
- Rules applied: liquidity < $10,000 or 0 pools -> AVOID; top 10 holders >= 80% -> AVOID; 24h move > 50% or liquidity < $100,000 or top 10 holders >= 50% or largest holder >= 30% -> REVIEW; otherwise PASS.
- This memo is a data summary, not investment advice. Re-run before any trade; prices and liquidity move fast.

Data: CoinGecko API. Attribution: "Data provided by CoinGecko" — see https://brand.coingecko.com
