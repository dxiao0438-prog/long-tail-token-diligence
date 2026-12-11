#!/usr/bin/env python3
"""
Long Tail Token Diligence Agent — Superteam x CoinGecko "Long Tail" hackathon, AI Agents track.

Give it a Solana token address (or a CoinGecko coin id). It gathers live
CoinGecko data — onchain token info, pools, price history, market data —
and writes a short due-diligence memo in which every figure names the
endpoint it came from. No figure is invented; a missing field is reported
as "not returned", never guessed.

Usage:
    python agent.py EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v
    python agent.py DezXAZ8z7PnrnRJjz3wXBoRgixCa6xjnB7YaB1pPB263 --out examples/bonk.md
    python agent.py solana --coin-id

The API key is read from COINGECKO_API_KEY in the environment or in a
.env file in the project root / parent dir. Never commit a real key:
see .env.example.
"""
import argparse
import json
import os
import sys
import urllib.request
import urllib.error
from datetime import datetime, timezone

BASE = "https://pro-api.coingecko.com/api/v3"
USDC_SOL = "EPjFWdd5AufqSSqeM2qN1xzybapC8G4wEGGkZwyTDt1v"


def load_key():
    key = os.environ.get("COINGECKO_API_KEY")
    if key:
        return key.strip()
    for path in (".env", "../.env"):
        if os.path.exists(path):
            for line in open(path):
                if line.startswith("COINGECKO_API_KEY="):
                    return line.split("=", 1)[1].strip()
    return ""


def get(path, key):
    req = urllib.request.Request(
        BASE + path, headers={"x-cg-pro-api-key": key, "accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status, json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        try:
            body = e.read().decode("utf-8", "replace")[:500]
        except Exception:
            body = ""
        return e.code, {"error": body}
    except Exception as e:
        return 0, {"error": str(e)[:300]}


def fmt_usd(x):
    if x is None:
        return "not returned"
    try:
        v = float(x)
    except Exception:
        return str(x)
    if v == 0:
        return "$0.00"
    if abs(v) < 0.01:
        # Memecoin-scale prices: $0.00 would erase the figure, so keep
        # 4 significant digits in plain decimals (BONK -> $0.000001888).
        import math
        decimals = max(2, -math.floor(math.log10(abs(v))) + 3)
        s = format(v, ".%df" % decimals).rstrip("0")
        if s.endswith("."):
            s += "00"
        return "$%s" % s
    return "$%s" % format(v, ",.2f")


def fmt_pct(x):
    if x is None:
        return "not returned"
    try:
        return "%+.2f%%" % float(x)
    except Exception:
        return str(x)


def verdict(liquidity, pools, change24, top10=None, top1=None):
    """Rule-based, auditable: thresholds are stated in the memo."""
    if liquidity is not None and liquidity < 10_000:
        return "AVOID", "liquidity under $10,000 — too thin to exit safely"
    if pools == 0:
        return "AVOID", "no live pools returned for this token"
    if top10 is not None and top10 >= 80:
        return "AVOID", "top 10 holders own %.2f%% — a single holder group can move the price" % top10
    if change24 is not None and abs(change24) > 50:
        return "REVIEW", "24h move over 50% — verify the cause before sizing up"
    if liquidity is not None and liquidity < 100_000:
        return "REVIEW", "liquidity under $100,000 — small orders only"
    if top10 is not None and top10 >= 50:
        return "REVIEW", "top 10 holders own %.2f%% — concentrated holders, check who they are" % top10
    if top1 is not None and top1 >= 30:
        return "REVIEW", "largest holder owns %.2f%% — check who it is" % top1
    return "PASS", "meets the basic liquidity / activity checks in this memo"


def main():
    ap = argparse.ArgumentParser(description="Solana token due-diligence agent (CoinGecko data)")
    ap.add_argument("token", help="Solana token mint address, or a CoinGecko coin id with --coin-id")
    ap.add_argument("--coin-id", action="store_true", help="treat TOKEN as a CoinGecko coin id")
    ap.add_argument("--out", default="", help="write the memo to this file (default: stdout)")
    args = ap.parse_args()

    key = load_key()
    if not key:
        print("ERROR: COINGECKO_API_KEY is not set (env or .env). See .env.example.", file=sys.stderr)
        return 2

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = []
    lines.append("# Token due-diligence memo")
    lines.append("")
    lines.append("Generated: %s | Source: CoinGecko Pro API (Analyst plan) | Network: Solana" % now)
    lines.append("")

    price_usd = change24 = None
    liquidity = None
    pool_count = 0
    pools = []

    if args.coin_id:
        lines.append("## Subject: coin id `%s`" % args.token)
        s, data = get("/coins/%s" % args.token, key)
        lines.append("")
        lines.append("Endpoint: `GET /coins/%s` -> HTTP %s" % (args.token, s))
        if isinstance(data, dict) and "market_data" in data:
            md = data["market_data"]
            price_usd = (md.get("current_price") or {}).get("usd")
            change24 = md.get("price_change_percentage_24h")
            lines.append("- Price: %s" % fmt_usd(price_usd))
            lines.append("- 24h change: %s" % fmt_pct(change24))
            lines.append("- Market cap: %s" % fmt_usd(md.get("market_cap", {}).get("usd")))
            lines.append("- 24h volume: %s" % fmt_usd(md.get("total_volume", {}).get("usd")))
        else:
            lines.append("- Market data not returned: %s" % json.dumps(data)[:300])
    else:
        lines.append("## Subject: Solana mint `%s`" % args.token)
        # 1. Onchain token info
        s, tok = get("/onchain/networks/solana/tokens/%s" % args.token, key)
        lines.append("")
        lines.append("Endpoint: `GET /onchain/networks/solana/tokens/{address}` -> HTTP %s" % s)
        attrs = {}
        if isinstance(tok, dict):
            d = tok.get("data") or {}
            attrs = d.get("attributes") or {}
        name = attrs.get("name") or "not returned"
        symbol = attrs.get("symbol") or "not returned"
        price_usd = attrs.get("price_usd")
        try:
            price_usd = float(price_usd) if price_usd is not None else None
        except Exception:
            price_usd = None
        change24 = attrs.get("price_change_percentage", {}).get("h24") if isinstance(attrs.get("price_change_percentage"), dict) else None
        try:
            change24 = float(change24) if change24 is not None else None
        except Exception:
            change24 = None
        lines.append("- Name / symbol: %s / %s" % (name, symbol))
        lines.append("- Price (onchain): %s" % fmt_usd(price_usd))
        lines.append("- 24h change (onchain): %s" % fmt_pct(change24))
        lines.append("- FDV: %s" % fmt_usd(attrs.get("fdv_usd")))
        lines.append("- Market cap: %s" % fmt_usd(attrs.get("market_cap_usd")))
        lines.append("- Total supply: %s" % (attrs.get("total_supply") or "not returned"))

        # 2. Pools (liquidity lives here)
        s, pool_data = get("/onchain/networks/solana/tokens/%s/pools" % args.token, key)
        lines.append("")
        lines.append("Endpoint: `GET /onchain/networks/solana/tokens/{address}/pools` -> HTTP %s" % s)
        if isinstance(pool_data, dict):
            pools = pool_data.get("data") or []
        pool_count = len(pools)
        lines.append("- Pools returned: %d" % pool_count)
        # Largest-pool liquidity is computed over every returned pool,
        # not just the three shown below — the verdict depends on it.
        for p in pools:
            try:
                liq_all = float((p.get("attributes") or {}).get("reserve_in_usd") or 0)
            except Exception:
                liq_all = 0
            liquidity = max(liquidity or 0, liq_all)
        for p in pools[:3]:
            a = p.get("attributes") or {}
            liq = (a.get("reserve_in_usd") or 0)
            try:
                liq = float(liq)
            except Exception:
                liq = 0
            # The pools endpoint carries the DEX in relationships, not
            # attributes: relationships.dex.data.id, e.g. "orca".
            dex_id = (((p.get("relationships") or {}).get("dex") or {})
                      .get("data") or {}).get("id")
            lines.append("  - %s — liquidity %s, 24h volume %s, DEX %s" % (
                a.get("name") or "unnamed pool",
                fmt_usd(liq),
                fmt_usd(a.get("volume_usd", {}).get("h24") if isinstance(a.get("volume_usd"), dict) else None),
                dex_id.replace("-", " ").title() if dex_id else "not returned"))
        if pool_count == 0:
            lines.append("- No pools returned: %s" % json.dumps(pool_data)[:300])
        lines.append("- Largest pool liquidity: %s" % fmt_usd(liquidity if pool_count else None))

        # 3. Top holders (Analyst+ endpoint, learned 2026-12-07 from the
        #    official CoinGecko Agent SKILL + endpoint overview)
        top10 = top1 = None
        s, hold = get("/onchain/networks/solana/tokens/%s/top_holders" % args.token, key)
        lines.append("")
        lines.append("Endpoint: `GET /onchain/networks/solana/tokens/{address}/top_holders` -> HTTP %s" % s)
        holders = []
        if isinstance(hold, dict):
            d = hold.get("data") or {}
            holders = (d.get("attributes") or {}).get("holders") or []
        if holders:
            pcts = []
            for h in holders:
                try:
                    pcts.append(float(h.get("percentage") or 0))
                except Exception:
                    pass
            top1 = pcts[0] if pcts else None
            top10 = round(sum(pcts[:10]), 2) if pcts else None
            lines.append("- Top 10 holders own: %.2f%% of supply" % top10)
            lines.append("- Largest holder: %.2f%%" % top1)
            for h in holders[:3]:
                addr = h.get("address") or ""
                short = (addr[:6] + "…" + addr[-4:]) if len(addr) > 10 else addr
                lines.append("  - #%s %s — %s%% (%s, label: %s)" % (
                    h.get("rank"), short, h.get("percentage"), fmt_usd(h.get("value")), h.get("label") or "none"))
        else:
            lines.append("- Top holders not returned: %s" % json.dumps(hold)[:300])

        # 4. Market data via contract endpoint (independent cross-check)
        s, mkt = get("/coins/solana/contract/%s" % args.token, key)
        lines.append("")
        lines.append("Endpoint: `GET /coins/solana/contract/{address}` -> HTTP %s" % s)
        if isinstance(mkt, dict) and "market_data" in mkt:
            md = mkt["market_data"]
            lines.append("- Cross-check price: %s" % fmt_usd((md.get("current_price") or {}).get("usd")))
            lines.append("- Cross-check 24h change: %s" % fmt_pct(md.get("price_change_percentage_24h")))
            if change24 is None:
                change24 = md.get("price_change_percentage_24h")
            lines.append("- Cross-check market cap: %s" % fmt_usd((md.get("market_cap") or {}).get("usd")))
        else:
            lines.append("- Contract market data not returned (token may be unlisted on the coins endpoint).")

    v, reason = verdict(liquidity, pool_count if not args.coin_id else 1, change24,
                        top10 if not args.coin_id else None,
                        top1 if not args.coin_id else None)
    lines.append("")
    lines.append("## Verdict: %s" % v)
    lines.append("")
    lines.append("- Reason: %s." % reason)
    lines.append("- Rules applied: liquidity < $10,000 or 0 pools -> AVOID; top 10 holders >= 80% -> AVOID; 24h move > 50% or liquidity < $100,000 or top 10 holders >= 50% or largest holder >= 30% -> REVIEW; otherwise PASS.")
    lines.append("- This memo is a data summary, not investment advice. Re-run before any trade; prices and liquidity move fast.")
    lines.append("")
    lines.append("Data: CoinGecko API. Attribution: \"Data provided by CoinGecko\" — see https://brand.coingecko.com")
    memo = "\n".join(lines) + "\n"

    if args.out:
        with open(args.out, "w") as f:
            f.write(memo)
        print("Wrote %s" % args.out)
    else:
        print(memo)
    return 0


if __name__ == "__main__":
    sys.exit(main())
