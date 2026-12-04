// Unified "why" card (owner 2026-11-20): ONE renderer for every desk / school card.
// Shape: title, verdict, grade, FOR list, AGAINST list, entry, stop, targets, R:R, evidence (n, t), horizon, source, note.
// Missing parts are shown as "-" or "not measured" (never invented). Pure function: no DOM access, no state.
function whyCardFmt(v){ if (v == null || v === "" || (typeof v === "number" && !isFinite(v))) return "-"; if (typeof v === "number") return v >= 1000 ? v.toLocaleString("en-US", {maximumFractionDigits: 0}) : v.toPrecision(5).replace(/\.?0+$/, ""); return esc(v); }
function whyCard(c, ar){
  c = c || {};
  const list = a => { const xs = Array.isArray(a) ? a : (a ? [a] : []); if (!xs.length) return ""; return "<ul>" + xs.slice(0, 8).map(x => `<li>${esc(typeof x === "object" && x ? (x.text || x.label || JSON.stringify(x)) : x)}</li>`).join("") + "</ul>"; };
  const has = a => Array.isArray(a) ? a.length > 0 : !!a;
  const px = a => Array.isArray(a) ? a.map(whyCardFmt).join(" / ") : whyCardFmt(a);
  const ev = c.evidence && typeof c.evidence === "object" ? `n=${whyCardFmt(c.evidence.n)} · t=${whyCardFmt(c.evidence.t)}` : (ar ? "الدليل: مش متقاس لسه" : "evidence: not measured yet");
  const lbl = (en, arTxt) => ar ? arTxt : en;
  const color = (c.color) || "#2ea043";
  return `<div class="cd" style="--vc:${color}">`
    + `<div class="hd"><b>${esc(c.title || "")}</b>`
    + (c.verdict ? `<span class="vb">${esc(c.verdict)}</span>` : "")
    + (c.grade != null && c.grade !== "" ? `<span class="mut">${lbl("grade", "درجة")}: ${whyCardFmt(c.grade)}</span>` : "") + `</div>`
    + `<div>${lbl("Entry", "دخول")}: ${px(c.entry)} | ${lbl("Stop", "وقف")}: ${whyCardFmt(c.stop)} | ${lbl("Targets", "أهداف")}: ${px(c.targets)}${c.rr != null ? ` | R:R ${whyCardFmt(c.rr)}` : ""}</div>`
    + (has(c.forList) ? `<div class="mut">${lbl("For", "مع")}</div>${list(c.forList)}` : "")
    + (has(c.againstList) ? `<div class="mut">${lbl("Against", "ضد")}</div>${list(c.againstList)}` : "")
    + `<div class="mut">${esc(ev)}${c.horizon ? " · " + esc(c.horizon) : ""}${c.source ? " · " + esc(c.source) : ""}</div>`
    + (c.note ? `<div class="mut">${esc(c.note)}</div>` : "")
    + `</div>`;
}
