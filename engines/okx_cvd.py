"""CVD over live OKX public trades. Snapshot now: delay_class live, not replay."""
from adapters.okx_trades import fetch_trades
from core.evidence import Evidence
from engines.cvd import cvd


def okx_cvd(inp, as_of):
    """inp: {'inst_id': 'BTC-USDT', 'limit': 100}. Trades newer than as_of are dropped by cvd()."""
    trades = fetch_trades(inp["inst_id"], inp.get("limit", 100))
    ev = cvd(trades, as_of)
    return Evidence(
        engine="okx_cvd", engine_version=ev.engine_version, value=ev.value,
        as_of=as_of, source=f"OKX public trades {inp['inst_id']}", delay_class="live",
        quality=ev.quality, license="OKX public API terms (not reviewed)",
        assumptions=ev.assumptions,
    )
