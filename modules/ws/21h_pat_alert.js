/* PAT-ALERT-BEGIN pattern alert (owner 2026-12-04): "whenever the chart takes any pattern from what we built, show it at once: a blinking light in the
   bottom-right corner, click = the list, and each row turns on its indicator". Works on every symbol / timeframe, even when the indicator itself is off.
   Closed candles only (the forming bar is left out, same rule as the brain), so a hit does not appear and vanish while a candle forms.
   Cost: the scan runs once per new closed candle (key = symbol | tf | bars | last closed time), never on every paint. */
const PA_SCHOOL = {ew:["Elliott","إليوت"], gann:["Gann","جان"], harm:["Harmonic","هارمونيك"], cp:["Chart pattern","باترن تشارت"], cdl:["Candles","شموع"], afib:["Fibonacci","فيبوناتشي"]};
Object.assign(CandleChart.prototype, {
  patScan(){   // -> [{id (Indicators-menu row), school, name, dir: "buy" | "sell" | null, why}] on closed candles
    const D = this.data.slice(0, -1), n = D.length, out = []; if (n < 60) return out;
    const add = (id, name, dir, why) => out.push({id, school:Lg(PA_SCHOOL[id][0], PA_SCHOOL[id][1]), name, dir, why:why || ""});
    const F = v => Number(Number(v).toPrecision(6));
    const plan = q => Lg("entry ", "دخول ") + F(q.entry) + Lg(" · stop ", " · وقف ") + F(q.stop) + Lg(" · target ", " · هدف ") + F(q.tps[0]);
    try { const full = this.data, keep = this._zzC; this.data = D; try { const z = this.ewZZ(), lbl = this.ewShapeLabel(); if (lbl && z.length && z[z.length-1].i >= n - 15) add("ew", lbl.replace(/^(Shape: |الشكل: )/, ""), null, Lg("newest pivots", "آخر قمم وقيعان")); } finally { this.data = full; this._zzC = keep; } } catch (e) {}
    ["elliott", "gann"].forEach(k => { try { const q = schoolCall(D, k); if (q) add(k === "elliott" ? "ew" : "gann", k === "elliott" ? Lg("golden-zone trade", "صفقة المنطقة الذهبية") : Lg("1x1 cross trade", "صفقة عبور 1x1"), q.dir === "long" ? "buy" : "sell", plan(q)); } catch (e) {} });
    try { harmFind(D, 3).slice(0, 2).forEach(h => { const last = h.pts[h.pts.length-1]; if (!last || last.i < n - 6) return;
      add("harm", h.name + (h.state === "forming" ? Lg(" (forming)", " (بيتكون)") : ""), h.dir === "long" || h.dir > 0 || h.dir === "bull" ? "buy" : "sell", h.plan ? plan({entry:h.plan.entry, stop:h.plan.stop, tps:h.plan.tps}) : ""); }); } catch (e) {}
    try { const P = cpFind(D); Object.keys(P).forEach(id => { const L = P[id][P[id].length-1]; if (!L || L[2] < n - 10) return; const nm = CP_NAMES[id] || [id, id, null]; add("cp", Lg(nm[0], nm[1]), nm[2], ""); }); } catch (e) {}
    try { cdlAt(D, n-1).forEach(id => { const c = CDL[id]; if (c && c[2]) add("cdl", Lg(c[0], c[1]), c[2], Lg("last closed candle", "آخر شمعة مقفولة")); }); } catch (e) {}
    return out; },
  patTick(){   // called after each paint: rescan only when a new candle closed, then update the corner light
    if (!this.host) return;
    let box = this._paBox;
    if (!this.palertOn || this.data.length < 61){ if (box) box.style.display = "none"; return; }
    const D = this.data, k = (this.sym || "") + "|" + (this.tf || "") + "|" + D.length + "|" + D[D.length-2].t;
    if (k !== this._paKey){ this._paKey = k; const hits = this.patScan(), sig = hits.map(h => h.id + h.name + h.dir).join("|");
      if (sig !== this._paSig){ this._paSig = sig; this._paNew = hits.length > 0; } this._paHits = hits; }
    const inTb = !!(this.tbHost && this.tbHost.isConnected);   // owner 2026-12-06: the bell moves off the chart into the panel's toolbar (small, no blinking); a chart without a toolbar keeps the corner button
    if (!box){ if (!inTb && getComputedStyle(this.host).position === "static") this.host.style.position = "relative";
      box = this._paBox = el("div", "palert" + (inTb ? " intb" : "")); box.innerHTML = '<button class="palb"></button><div class="palist"></div>'; (inTb ? this.tbHost : this.host).append(box);
      box.addEventListener("pointerdown", e => e.stopPropagation());
      box.querySelector(".palb").onclick = e => { e.stopPropagation(); this._paNew = false; const L = box.querySelector(".palist"); L.style.display = L.style.display === "block" ? "none" : "block";
        if (box.classList.contains("intb")){ const r = e.currentTarget.getBoundingClientRect(); L.style.position = "fixed"; L.style.top = (r.bottom + 3) + "px"; L.style.left = Math.max(4, Math.min(r.right - 360, innerWidth - 364)) + "px"; L.style.right = "auto"; }   // the toolbar clips its overflow
        this.patList(); this.patTick(); }; }
    const hits = this._paHits || [], b = box.querySelector(".palb");
    box.style.display = hits.length ? (inTb ? "inline-block" : "block") : "none"; if (!inTb){ box.style.right = (this.W - this.PR + 8) + "px"; box.style.bottom = "30px"; }
    b.textContent = "🔔 " + hits.length; b.title = Lg("Patterns found on closed candles - click for the list", "أنماط اتلقطت على الشموع المقفولة - دوس للقايمة");
    b.classList.toggle("blink", !!this._paNew);
    if (!hits.length) box.querySelector(".palist").style.display = "none"; },
  patList(){   // the list: one row per hit; "Show" turns that indicator on (and flashes its row in the Indicators window)
    const L = this._paBox && this._paBox.querySelector(".palist"); if (!L) return; L.innerHTML = "";
    const head = el("div", "palh", Lg("Found now (closed candles · rules to test, not proven)", "اللي اتلقط دلوقتي (شموع مقفولة · قواعد بتتجرب، مش مضمونة)")); L.append(head);
    const all = el("button", "palall", Lg("Show all on the chart", "اظهر الكل على التشارت"));
    all.onclick = e => { e.stopPropagation(); [...new Set((this._paHits || []).map(h => h.id))].forEach(id => this.indSet && this.indSet(id, true)); this.draw(); }; L.append(all);
    (this._paHits || []).forEach(h => { const r = el("div", "palr"), on = this.indInfo && this.indInfo(h.id) && this.indInfo(h.id).on;
      r.append(el("span", "pald " + (h.dir === "buy" ? "up" : h.dir === "sell" ? "dn" : ""), h.dir === "buy" ? "▲" : h.dir === "sell" ? "▼" : "•"));
      const t = el("span", "palt"); t.append(el("b", null, esc(h.school)), document.createTextNode(" · " + h.name + (h.why ? " — " + h.why : ""))); r.append(t);
      const s = el("button", on ? "on" : null, on ? Lg("On", "شغال") : Lg("Show", "اظهر"));
      s.onclick = e => { e.stopPropagation(); this.indSet && this.indSet(h.id, true); this.openInd && this.openInd(h.id); this.draw(); this.patList(); }; r.append(s); L.append(r); });
  }
});
/* PAT-ALERT-END */
