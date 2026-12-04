"""Candlestick patterns on our own candles (any market / timeframe). Same rules in the chart JS (`cdlScan` in
modules/ws/10_feeds_charts_math.js; parity test tests/test_candles_js_parity.py). Textbook shapes with this dashboard's own
thresholds; the buy / sell bias is the usual textbook one, NOT a tested edge.

Measures per bar: body = |c - o|, range = h - l, upper / lower wick; "avg body" / "avg range" = mean of the 10 bars before.
Trend before the bar = close 1 bar ago minus close 6 bars ago (down < 0, up > 0): a hammer needs a fall before it, a
hanging man a rise, and so on.
"""
from __future__ import annotations

# id -> (English, Arabic, bias)
CANDLES = {
    "doji": ("Doji", "دوجي", None), "doji_dragonfly": ("Dragonfly doji", "دوجي اليعسوب", "buy"),
    "doji_gravestone": ("Gravestone doji", "دوجي شاهد القبر", "sell"), "spinning_top": ("Spinning top", "سبينينج توب", None),
    "hammer": ("Hammer", "مطرقة", "buy"), "hanging_man": ("Hanging man", "الرجل المشنوق", "sell"),
    "inv_hammer": ("Inverted hammer", "مطرقة مقلوبة", "buy"), "shooting_star": ("Shooting star", "الشهاب", "sell"),
    "marubozu_bull": ("Bullish marubozu", "ماروبوزو صاعد", "buy"), "marubozu_bear": ("Bearish marubozu", "ماروبوزو هابط", "sell"),
    "engulf_bull": ("Bullish engulfing", "ابتلاع شرائي", "buy"), "engulf_bear": ("Bearish engulfing", "ابتلاع بيعي", "sell"),
    "harami_bull": ("Bullish harami", "هارامي صاعد", "buy"), "harami_bear": ("Bearish harami", "هارامي هابط", "sell"),
    "piercing": ("Piercing line", "خط الاختراق", "buy"), "dark_cloud": ("Dark cloud cover", "السحابة السوداء", "sell"),
    "morning_star": ("Morning star", "نجمة الصباح", "buy"), "evening_star": ("Evening star", "نجمة المساء", "sell"),
    "three_soldiers": ("Three white soldiers", "الجنود الثلاثة البيض", "buy"), "three_crows": ("Three black crows", "الغربان الثلاثة السود", "sell"),
    "tweezer_bottom": ("Tweezer bottom", "قاع الملقاط", "buy"), "tweezer_top": ("Tweezer top", "قمة الملقاط", "sell"),
    "inside_bar": ("Inside bar", "شمعة داخلية", None), "outside_bar": ("Outside bar", "شمعة خارجية", None),
    "three_inside_up": ("Three inside up", "الثلاثة الداخلية الصاعدة", "buy"),
    "three_inside_down": ("Three inside down", "الثلاثة الداخلية الهابطة", "sell"),
    "three_outside_up": ("Three outside up", "الثلاثة الخارجية الصاعدة", "buy"),
    "three_outside_down": ("Three outside down", "الثلاثة الخارجية الهابطة", "sell"),
    "abandoned_baby_bull": ("Bullish abandoned baby", "الطفل المهجور الصاعد", "buy"),
    "abandoned_baby_bear": ("Bearish abandoned baby", "الطفل المهجور الهابط", "sell"),
    "kicker_bull": ("Bullish kicker", "الركلة الصاعدة", "buy"), "kicker_bear": ("Bearish kicker", "الركلة الهابطة", "sell"),
    "belt_hold_bull": ("Bullish belt hold", "الحزام الصاعد", "buy"), "belt_hold_bear": ("Bearish belt hold", "الحزام الهابط", "sell"),
    "tasuki_up": ("Upside tasuki gap", "فجوة تاسوكي الصاعدة", "buy"), "tasuki_down": ("Downside tasuki gap", "فجوة تاسوكي الهابطة", "sell"),
    "rising_three": ("Rising three methods", "الطرق الثلاثة الصاعدة", "buy"),
    "falling_three": ("Falling three methods", "الطرق الثلاثة الهابطة", "sell"),
    "on_neck": ("On-neck line", "خط على الرقبة", "sell"), "in_neck": ("In-neck line", "خط في الرقبة", "sell"),
}
SHORT = {"doji": "Dj", "doji_dragonfly": "DjD", "doji_gravestone": "DjG", "spinning_top": "ST", "hammer": "Hm", "hanging_man": "HM",
         "inv_hammer": "IH", "shooting_star": "SS", "marubozu_bull": "Mb+", "marubozu_bear": "Mb-", "engulf_bull": "En+",
         "engulf_bear": "En-", "harami_bull": "Hr+", "harami_bear": "Hr-", "piercing": "Pc", "dark_cloud": "DC", "morning_star": "MS",
         "evening_star": "ES", "three_soldiers": "3W", "three_crows": "3B", "tweezer_bottom": "Tz+", "tweezer_top": "Tz-",
         "inside_bar": "IB", "outside_bar": "OB", "three_inside_up": "3I+", "three_inside_down": "3I-",
         "three_outside_up": "3O+", "three_outside_down": "3O-", "abandoned_baby_bull": "AB+", "abandoned_baby_bear": "AB-",
         "kicker_bull": "K+", "kicker_bear": "K-", "belt_hold_bull": "BH+", "belt_hold_bear": "BH-", "tasuki_up": "Tk+",
         "tasuki_down": "Tk-", "rising_three": "R3", "falling_three": "F3", "on_neck": "ON", "in_neck": "IN"}


def at(o, h, l, c, i):
    """Pattern ids that complete on bar i (lists / arrays of floats; i >= 10)."""
    if i < 10:
        return []
    body = lambda k: abs(c[k] - o[k])          # noqa: E731
    rng = lambda k: h[k] - l[k]                # noqa: E731
    up_w = lambda k: h[k] - max(o[k], c[k])    # noqa: E731
    lo_w = lambda k: min(o[k], c[k]) - l[k]    # noqa: E731
    bull = lambda k: c[k] > o[k]               # noqa: E731
    bear = lambda k: c[k] < o[k]               # noqa: E731
    ab = sum(body(k) for k in range(i - 10, i)) / 10
    ar = sum(rng(k) for k in range(i - 10, i)) / 10
    tr = c[i - 1] - c[i - 6]
    b, r, u, w = body(i), rng(i), up_w(i), lo_w(i)
    out = []
    if r <= 0:
        return out
    # one-bar shapes
    if b <= 0.1 * r:
        if u <= 0.1 * r and w >= 0.6 * r:
            out.append("doji_dragonfly")
        elif w <= 0.1 * r and u >= 0.6 * r:
            out.append("doji_gravestone")
        else:
            out.append("doji")
    else:
        if w >= 2 * b and u <= 0.5 * b:
            if tr < 0:
                out.append("hammer")
            elif tr > 0:
                out.append("hanging_man")
        elif u >= 2 * b and w <= 0.5 * b:
            if tr < 0:
                out.append("inv_hammer")
            elif tr > 0:
                out.append("shooting_star")
        elif b <= 0.3 * r and u >= b and w >= b:
            out.append("spinning_top")
        if b >= 0.95 * r and b >= ab:
            out.append("marubozu_bull" if bull(i) else "marubozu_bear")
    # two-bar shapes (j = the bar before)
    j = i - 1
    bj = body(j)
    if bear(j) and bull(i) and o[i] <= c[j] and c[i] >= o[j] and b > bj:
        out.append("engulf_bull")
    elif bull(j) and bear(i) and o[i] >= c[j] and c[i] <= o[j] and b > bj:
        out.append("engulf_bear")
    if bear(j) and bj >= ab and bull(i) and max(o[i], c[i]) <= o[j] and min(o[i], c[i]) >= c[j] and b < 0.6 * bj:
        out.append("harami_bull")
    elif bull(j) and bj >= ab and bear(i) and max(o[i], c[i]) <= c[j] and min(o[i], c[i]) >= o[j] and b < 0.6 * bj:
        out.append("harami_bear")
    if bear(j) and bj >= ab and bull(i) and o[i] <= c[j] and (o[j] + c[j]) / 2 < c[i] < o[j]:
        out.append("piercing")
    elif bull(j) and bj >= ab and bear(i) and o[i] >= c[j] and o[j] < c[i] < (o[j] + c[j]) / 2:
        out.append("dark_cloud")
    if tr < 0 and bear(j) and bull(i) and abs(l[i] - l[j]) <= 0.1 * ar:
        out.append("tweezer_bottom")
    elif tr > 0 and bull(j) and bear(i) and abs(h[i] - h[j]) <= 0.1 * ar:
        out.append("tweezer_top")
    if h[i] < h[j] and l[i] > l[j]:
        out.append("inside_bar")
    elif h[i] > h[j] and l[i] < l[j] and "engulf_bull" not in out and "engulf_bear" not in out:
        out.append("outside_bar")
    # three-bar shapes (k = two bars before)
    k = i - 2
    bk = body(k)
    if bear(k) and bk >= ab and body(j) <= 0.3 * bk and bull(i) and c[i] > (o[k] + c[k]) / 2:
        out.append("morning_star")
    elif bull(k) and bk >= ab and body(j) <= 0.3 * bk and bear(i) and c[i] < (o[k] + c[k]) / 2:
        out.append("evening_star")
    tri = (k, j, i)
    if all(bull(x) and body(x) >= 0.6 * ab and up_w(x) <= 0.3 * body(x) for x in tri) and c[k] < c[j] < c[i] \
            and o[k] <= o[j] <= c[k] and o[j] <= o[i] <= c[j]:
        out.append("three_soldiers")
    elif all(bear(x) and body(x) >= 0.6 * ab and lo_w(x) <= 0.3 * body(x) for x in tri) and c[k] > c[j] > c[i] \
            and c[k] <= o[j] <= o[k] and c[j] <= o[i] <= o[j]:
        out.append("three_crows")
    # round 2 (2026-12-04): more textbook shapes, same measures
    if bear(k) and bk >= ab and bull(j) and max(o[j], c[j]) <= o[k] and min(o[j], c[j]) >= c[k] and bj < 0.6 * bk \
            and bull(i) and c[i] > o[k]:
        out.append("three_inside_up")
    elif bull(k) and bk >= ab and bear(j) and max(o[j], c[j]) <= c[k] and min(o[j], c[j]) >= o[k] and bj < 0.6 * bk \
            and bear(i) and c[i] < o[k]:
        out.append("three_inside_down")
    if bear(k) and bull(j) and o[j] <= c[k] and c[j] >= o[k] and bj > bk and bull(i) and c[i] > c[j]:
        out.append("three_outside_up")
    elif bull(k) and bear(j) and o[j] >= c[k] and c[j] <= o[k] and bj > bk and bear(i) and c[i] < c[j]:
        out.append("three_outside_down")
    rj = rng(j)
    if bear(k) and bk >= ab and rj > 0 and bj <= 0.1 * rj and h[j] < l[k] and h[j] < l[i] and bull(i):
        out.append("abandoned_baby_bull")
    elif bull(k) and bk >= ab and rj > 0 and bj <= 0.1 * rj and l[j] > h[k] and l[j] > h[i] and bear(i):
        out.append("abandoned_baby_bear")
    if bear(j) and bj >= ab and bull(i) and b >= ab and o[i] > o[j]:
        out.append("kicker_bull")
    elif bull(j) and bj >= ab and bear(i) and b >= ab and o[i] < o[j]:
        out.append("kicker_bear")
    if tr < 0 and bull(i) and b >= ab and w <= 0.05 * r:
        out.append("belt_hold_bull")
    elif tr > 0 and bear(i) and b >= ab and u <= 0.05 * r:
        out.append("belt_hold_bear")
    if bull(k) and bull(j) and l[j] > h[k] and bear(i) and o[j] < o[i] < c[j] and h[k] < c[i] < l[j]:
        out.append("tasuki_up")
    elif bear(k) and bear(j) and h[j] < l[k] and bull(i) and c[j] < o[i] < o[j] and h[j] < c[i] < l[k]:
        out.append("tasuki_down")
    m = i - 4
    bm = body(m)
    mid = range(i - 3, i)
    if bull(m) and bm >= ab and bull(i) and b >= ab and c[i] > c[m] \
            and all(body(x) <= 0.5 * bm and h[x] <= h[m] and l[x] >= l[m] for x in mid):
        out.append("rising_three")
    elif bear(m) and bm >= ab and bear(i) and b >= ab and c[i] < c[m] \
            and all(body(x) <= 0.5 * bm and h[x] <= h[m] and l[x] >= l[m] for x in mid):
        out.append("falling_three")
    if tr < 0 and bear(j) and bj >= ab and bull(i) and o[i] < l[j] and abs(c[i] - l[j]) <= 0.05 * ar:
        out.append("on_neck")
    elif tr < 0 and bear(j) and bj >= ab and bull(i) and o[i] < c[j] and c[j] <= c[i] <= c[j] + 0.1 * bj:
        out.append("in_neck")
    return out


def scan(df, last=150):
    """[(bar index, [ids])] for the newest `last` bars of a DataFrame with open / high / low / close."""
    o, h, l, c = (df[x].astype(float).tolist() for x in ("open", "high", "low", "close"))
    n = len(c)
    res = []
    for i in range(max(10, n - last), n):
        ids = at(o, h, l, c, i)
        if ids:
            res.append((i, ids))
    return res
