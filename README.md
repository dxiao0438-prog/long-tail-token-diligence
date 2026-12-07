# Long Tail Token Diligence Agent

A Solana token due-diligence agent for the Superteam × CoinGecko **"Long Tail"** hackathon, **AI Agents track**.

**Problem:** before buying an unfamiliar Solana token, a trader has to check price, liquidity, pools and market data across several pages — and most "research" bots invent numbers. **This agent does one job:** take a Solana mint address, gather live CoinGecko data, and write a short memo where **every figure names the endpoint it came from**. Nothing is invented; a missing field is reported as "not returned".

**Who it is for:** any Solana trader checking a token before a first buy, and any agent that needs a grounded price/liquidity check before swapping.

## Quick start

```bash
python3 agent.py EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v   # USDC on Solana
python3 agent.py DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263 --out examples/bonk.md
python3 agent.py solana --coin-id
```

Setup:

```bash
cp .env.example .env   # then put your key in .env (never commit it)
python3 agent.py <solana-mint-address>
```

No dependencies beyond Python 3.10+ standard library.

## How CoinGecko API is used

All data comes from the CoinGecko **Pro API** (Analyst plan, key in `COINGECKO_API_KEY`, header `x-cg-pro-api-key`):

- `GET /onchain/networks/solana/tokens/{address}` — token name, symbol, onchain price, 24h change, FDV, market cap, supply.
- `GET /onchain/networks/solana/tokens/{address}/pools` — live pools, per-pool liquidity and 24h volume; the largest pool sets the liquidity figure.
- `GET /onchain/networks/solana/tokens/{address}/top_holders` — top 10 holders by share (Analyst+; learned 2026-12-07 from the official CoinGecko Agent SKILL + endpoint overview). Holder concentration feeds the verdict.
- `GET /coins/solana/contract/{address}` — independent market-data cross-check (price, 24h change, market cap).
- `GET /coins/{id}` — same memo for a CoinGecko coin id (`--coin-id`).
- `GET /simple/price` — used in development to verify the key (see `examples/`).

Every figure in the memo is followed by the endpoint that returned it. Data: CoinGecko API. Attribution: "Data provided by CoinGecko".

## How Solana is used

- The subject is always a **Solana** mint address; all onchain reads use network id `solana`.
- Token info, pools and liquidity are Solana onchain data from CoinGecko's onchain endpoints (360+ networks are covered by the API; this agent is Solana-only by design).
- The verdict rules are Solana-trading rules: pool liquidity is the exit-liquidity check, and a token with no live pools is an automatic AVOID.

## Verdict rules (stated in every memo)

- Liquidity < $10,000 or 0 pools → **AVOID**
- Top 10 holders ≥ 80% → **AVOID**
- 24h move > 50% or liquidity < $100,000 or top 10 holders ≥ 50% or largest holder ≥ 30% → **REVIEW**
- Otherwise → **PASS**

This memo is a data summary, not investment advice.

## Project status

Built 2026-12-07, during the hackathon build window (1–15 Dec 2026). New project, no prior code.

## Live demo

**https://dxiao0438-prog.github.io/long-tail-token-diligence/demo/** — live on GitHub Pages (free). Static demo page: live keyless price widget (Bitcoin/Solana) + the two pre-generated memos (USDC, BONK). You can also open `demo/index.html` locally, or serve the repo root (`python3 -m http.server`) and visit `/demo/`.

Demo video (66 seconds): https://youtu.be/XPzTOcMRXJQ

## Screenshots

![Live demo page with keyless price widget and the USDC memo](screenshots/demo-page.png)

![USDC memo verdict and the BONK memo](screenshots/bonk-memo.png)
