"""OKX public recent trades (no API key). Read-only; returns cvd-ready trade dicts."""
import json
import re
import urllib.parse
import urllib.request

URL = "https://www.okx.com/api/v5/market/trades"
INST_RE = re.compile(r"^[A-Z0-9]{2,12}-[A-Z0-9]{2,12}$")
MAX_LIMIT = 500
TIMEOUT_S = 10


def fetch_trades(inst_id, limit=100, opener=urllib.request.urlopen):
    """Return [{'ts','side','qty','px'}] for inst_id, newest first. Raises on bad input or API error."""
    if not INST_RE.match(inst_id):
        raise ValueError(f"bad instId: {inst_id!r}")
    limit = max(1, min(int(limit), MAX_LIMIT))
    query = urllib.parse.urlencode({"instId": inst_id, "limit": limit})
    req = urllib.request.Request(f"{URL}?{query}", headers={"User-Agent": "ii-research/0.1"})
    with opener(req, timeout=TIMEOUT_S) as resp:
        body = json.loads(resp.read(2_000_000))
    if body.get("code") != "0":
        raise RuntimeError(f"okx error {body.get('code')}: {body.get('msg')}")
    out = []
    for t in body["data"]:
        if t["side"] not in ("buy", "sell"):
            raise ValueError(f"bad side: {t['side']}")
        out.append({"ts": int(t["ts"]), "side": t["side"],
                    "qty": float(t["sz"]), "px": float(t["px"])})
    return out
