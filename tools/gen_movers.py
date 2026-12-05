#!/usr/bin/env python3
"""Public 24h movers for the earlyedge start page. Public endpoint, no API keys. Writes only OUT."""
from __future__ import annotations

import json
import os
import tempfile
import time
import urllib.request
from datetime import datetime, timezone

OUT = os.environ.get("EE_MOVERS_OUT", "./movers_latest.json")
URL = "https://fapi.binance.com/fapi/v1/ticker/24hr"
UA = "earlyedge-start-movers/1.0"
STABLE = {
    "USDTUSDT", "USDCUSDT", "BUSDUSDT", "TUSDUSDT", "FDUSDUSDT",
    "DAIUSDT", "USDPUSDT", "USDEUSDT", "BFUSDUSDT",
}


def _load():
    req = urllib.request.Request(URL, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = json.loads(r.read().decode())
    rows = []
    for x in data:
        if not isinstance(x, dict):
            continue
        sym = str(x.get("symbol") or "")
        if not sym.endswith("USDT") or sym in STABLE:
            continue
        if x.get("lastPrice") is None:
            continue
        try:
            chg = float(x.get("priceChangePercent"))
        except (TypeError, ValueError):
            continue
        rows.append({"symbol": sym, "zwrot_24h": chg})
    rows.sort(key=lambda r: r["zwrot_24h"], reverse=True)
    gainers = rows[:15]
    losers = list(reversed(rows[-15:]))
    return gainers, losers


def main() -> int:
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    try:
        gainers, losers = _load()
    except Exception as e:
        print(time.strftime("%F %T"), "ERR", type(e).__name__, e)
        return 1
    if len(gainers) < 3 or len(losers) < 3:
        print(time.strftime("%F %T"), "ERR too few rows", len(gainers), len(losers))
        return 1
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S+00:00")
    payload = {
        "generated_utc": now,
        "source": "binance_fapi_ticker24hr",
        "gainers": gainers,
        "losers": losers,
    }
    raw = json.dumps(payload, separators=(",", ":"), ensure_ascii=False)
    fd, tmp = tempfile.mkstemp(prefix="movers.", suffix=".tmp", dir=os.path.dirname(OUT))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(raw)
        os.replace(tmp, OUT)
        os.chmod(OUT, 0o644)
    except Exception:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise
    print(time.strftime("%F %T"), "ok", len(raw), "bytes; gainers", gainers[0]["symbol"],
          "losers", losers[0]["symbol"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
