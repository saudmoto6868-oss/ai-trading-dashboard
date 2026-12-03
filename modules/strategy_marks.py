"""Per-strategy setup marks: every signal of every detector, drawn with its own entry / stop / target and exit.

Single source of truth: the marks come from the same walk-forward engine as the strategy lab
(modules/strategy_lab.walk), so what the chart shows is what the lab tested. No re-implementation of any detector.

For each signal (one per key per COOLDOWN bars, as in the lab):
  side    LONG / SHORT
  i       signal bar index (entry = that bar's close, as in the lab)
  entry   close of bar i
  stop    entry -/+ STOP_ATR x ATR(14) at bar i
  target  entry +/- RR x stop distance
  exit_i  bar where stop or target was hit (same order as the lab: stop first if both in one bar), or the horizon end
  r       the lab's R result for that signal

Each key gets its own colour (golden-angle hue over the sorted key list), so two strategies never share a colour.
Pure Python except chart_html (Lightweight Charts, the vendored library the 2.6 chart already uses).

Honest limits: a stop / target / entry LINE per setup, not a filled box (Lightweight Charts has no box primitive here);
results are replay on the candles given, not evidence (see strategy_lab for the tested numbers and costs).
"""
from __future__ import annotations

import colorsys
import pandas as pd
import json

from modules import strategy_lab as sl


def colour_for(key: str, keys) -> str:
    """Stable colour per key. Golden-angle hue over the sorted key list: neighbours never look alike."""
    ordered = sorted(set(keys) | {key})
    idx = ordered.index(key)
    hue = (idx * 0.618033988749895) % 1.0
    r, g, b = colorsys.hls_to_rgb(hue, 0.6, 0.75)
    return "#%02x%02x%02x" % (int(r * 255), int(g * 255), int(b * 255))


def _exit_index(hi, lo, cl, i, d, stop_d, H, rr):
    """Bar where the trade ends, same rule order as strategy_lab._outcome (stop first if both touch in one bar)."""
    e = cl[i]; sl_ = e - d * stop_d; tp = e + d * rr * stop_d
    for j in range(i + 1, min(len(cl), i + 1 + H)):
        if (lo[j] <= sl_) if d > 0 else (hi[j] >= sl_):
            return j, "stopped"
        if (hi[j] >= tp) if d > 0 else (lo[j] <= tp):
            return j, "target"
    return min(len(cl) - 1, i + H), "time"


def marks(df, tf: str, stride: int = 4, seed: int = 0) -> list[dict]:
    """All setup marks of one chart (df = candles with time / open / high / low / close / volume)."""
    from modules.signals import atr_series
    events, _bars = sl.walk(df, tf, stride=stride, seed=seed)
    hi, lo, cl = (df[c].values for c in ("high", "low", "close"))
    atr = atr_series(df, 14).values
    H = sl.HORIZON[tf]
    keys = {e["key"] for e in events}
    out = []
    for e in events:
        i, d = e["i"], e["d"]
        stop_d = sl.STOP_ATR * atr[i]
        exit_i, why = _exit_index(hi, lo, cl, i, d, stop_d, H, sl.RR)
        out.append({
            "key": e["key"], "school": sl.SCHOOL.get(e["key"], e["fam"]), "colour": colour_for(e["key"], keys),
            "side": "LONG" if d > 0 else "SHORT", "i": int(i), "exit_i": int(exit_i), "why": why,
            "time": str(df["time"].iloc[i]), "entry": float(cl[i]),
            "stop": float(cl[i] - d * stop_d), "target": float(cl[i] + d * sl.RR * stop_d),
            "r": float(e["r"]),
        })
    out.sort(key=lambda m: (m["i"], m["key"]))
    return out


def chart_html(df, mark_list, height: int = 560) -> str:
    """Candles + one entry / stop / target line set per mark (its own colour), arrow at the signal bar, and a key legend
    with a checkbox per strategy (hides / shows that strategy's marks)."""
    import html as _html
    from modules.two_six_chart import LIB
    times = [int(t.timestamp()) for t in df["time"]]
    candles = [{"time": t, "open": float(o), "high": float(h), "low": float(lo), "close": float(c)}
               for t, o, h, lo, c in zip(times, df["open"], df["high"], df["low"], df["close"])]
    keys = sorted({m["key"] for m in mark_list})
    legend = {k: {"colour": next(m["colour"] for m in mark_list if m["key"] == k),
                  "school": next(m["school"] for m in mark_list if m["key"] == k),
                  "n": sum(1 for m in mark_list if m["key"] == k)} for k in keys}
    with open(LIB, encoding="utf-8") as f:
        lib = f.read().replace("</script", "<\\/script")
    data = json.dumps({"c": candles, "t": times, "m": mark_list, "legend": legend}).replace("</", "<\\/")
    boxes = "".join(
        f'<label style="margin-right:10px;white-space:nowrap"><input type="checkbox" checked data-k="{_html.escape(k)}">'
        f'<span style="color:{v["colour"]}">■</span> {_html.escape(k)} <span style="color:#888">({_html.escape(v["school"])}, n={v["n"]})</span></label>'
        for k, v in legend.items())
    return """<div id="lg" style="font:12px sans-serif;color:#ccc;padding:4px;line-height:1.9">{boxes}</div>
<div id="c" style="width:100%;height:{h}px"></div><script>{lib}</script><script>
const D={data},T=D.t,el=document.getElementById('c');
const ch=LightweightCharts.createChart(el,{{width:el.clientWidth,height:{h},layout:{{background:{{color:'#0e1117'}},textColor:'#ccc'}},
 grid:{{vertLines:{{color:'#1c2030'}},horzLines:{{color:'#1c2030'}}}},timeScale:{{timeVisible:true}}}});
const cs=ch.addCandlestickSeries({{upColor:'#26a69a',downColor:'#ef5350',borderVisible:false,wickUpColor:'#26a69a',wickDownColor:'#ef5350'}});
cs.setData(D.c);
const byKey={{}},hid=new Set();let allMk=[];
D.m.forEach(m=>{{const buy=m.side==='LONG',col=m.colour,end=Math.max(m.exit_i,m.i+1);
 const add=(v,style)=>{{const s=ch.addLineSeries({{color:col,lineWidth:1,lineStyle:style||0,priceLineVisible:false,lastValueVisible:false,crosshairMarkerVisible:false}});
   s.setData([{{time:T[m.i],value:v}},{{time:T[end],value:v}}]);(byKey[m.key]=byKey[m.key]||[]).push(s);}};
 add(m.entry,0); add(m.stop,2); add(m.target,2);
 allMk.push({{k:m.key,time:T[m.i],position:buy?'belowBar':'aboveBar',color:col,shape:buy?'arrowUp':'arrowDown',text:m.key+' '+m.side+' '+(m.r>0?'+':'')+m.r.toFixed(2)+'R'}});
}});
allMk.sort((x,y)=>x.time-y.time);
function refreshMarks(){{cs.setMarkers(allMk.filter(x=>!hid.has(x.k)).map(({{k,...rest}})=>rest));}}
refreshMarks();
document.querySelectorAll('#lg input').forEach(cb=>cb.addEventListener('change',()=>{{
 const k=cb.dataset.k;if(cb.checked)hid.delete(k);else hid.add(k);
 (byKey[k]||[]).forEach(s=>s.applyOptions({{visible:cb.checked}}));refreshMarks();}}));
const last=T.length-1;ch.timeScale().setVisibleLogicalRange({{from:Math.max(0,last-160),to:last+5}});
addEventListener('resize',()=>ch.applyOptions({{width:el.clientWidth}}));
</script>""".format(h=height, lib=lib, data=data, boxes=boxes)


# ---- export for the Workspace (JS draws the boxes; Python computes them once, from the lab's own walk) ----
MARKS_DIR = sl.ROOT / "data" / "strat_marks"


def _ms(ts) -> int:
    return int(pd.Timestamp(ts).value // 10**6)


def export(df, tf: str, symbol: str, last_bars: int = 500, stride: int = 4) -> dict:
    """JSON-able payload for one symbol and timeframe: the marks whose signal bar is in the last `last_bars` candles.
    Times are epoch milliseconds, so the Workspace can place each box without knowing the bar index."""
    ms = marks(df, tf, stride=stride)
    t_first = _ms(df["time"].iloc[max(0, len(df) - last_bars)])
    out = []
    for m in ms:
        if _ms(df["time"].iloc[m["i"]]) < t_first:
            continue
        out.append({"key": m["key"], "school": m["school"], "colour": m["colour"], "side": m["side"],
                    "t": _ms(df["time"].iloc[m["i"]]), "te": _ms(df["time"].iloc[m["exit_i"]]),
                    "entry": m["entry"], "stop": m["stop"], "target": m["target"], "why": m["why"], "r": round(m["r"], 3)})
    return {"symbol": symbol, "tf": tf, "bars": int(min(last_bars, len(df))), "marks": out,
            "note": "replay of the strategy lab walk on these candles; not evidence (see STRATEGY_LAB.md)"}


def load_all(path=None) -> dict:
    """{'SYMBOL|tf': payload} for every file in data/strat_marks (empty dict if none)."""
    import json as _json
    from pathlib import Path as _P
    d = _P(path) if path else MARKS_DIR
    out = {}
    if d.exists():
        for f in sorted(d.glob("*.json")):
            try:
                p = _json.loads(f.read_text(encoding="utf-8"))
                out[f"{p['symbol']}|{p['tf']}"] = p
            except Exception:
                continue
    return out
