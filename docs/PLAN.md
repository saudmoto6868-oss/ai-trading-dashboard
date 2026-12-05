# خطة التكامل الشاملة — Institutional Intelligence

**الحالة:** مسودة للمراجعة. لا تنفيذ ولا دمج ولا نشر قبل موافقة المالك.
**التاريخ:** 2026-12-05
**المصادر:** غرفة الاجتماعات (فرع `feat/institutional-intelligence-standalone`)، `docs/REMAINING_SCHOOLS.md`، `docs/SCHOOLS_MISSING_2026-11-20.md`، `docs/COMPETITOR_GAP_PLAN_2026-11-20.md`، `docs/AI_INTEGRATION_PLAN_2026-11-20.md`، `docs/MEETING_AI_TRENDS_TOOLS.md`، وكود `ai-trading-dashboard`.

> **حدود هذه الخطة:** مبنية على وثائق المشروع وكودها. لم يُجرَ بحث ويب جديد في هذه الجلسة. كل ادعاء عن ترخيص مزود أو حدود API أو أداء خارجي = **غير متحقق** حتى يثبته مصدر رسمي. Gemini مكلّف بالتحقق (الغرفة §7، §8).

---

## 1. الجرد: ما الموجود فعلاً

### 1.1 داخل ai-trading-dashboard (مصدر التكامل، لا نسخ)
| المجال | الموجود | الملف |
|---|---|---|
| المدارس المنفّذة | Elliott، Gann، Harmonic (AB=CD، 5-0)، 40 نمط شمعة، 25+ نمط شارت، Fibonacci (أدوات كاملة)، Ichimoku، Keltner، Supertrend، Bump-and-run | `modules/candles.py`، `modules/patterns.py`، `modules/elliott_shapes.py`، `modules/ws/*` |
| Order flow | CVD، Volume Profile، absorption، order blocks | `modules/own_orderflow.py`، `modules/orderflow_panel.py` |
| Options | Deribit BTC/ETH + DVOL، GEX (افتراض dealer sign)، Cboe delayed parser (mock-only)، Unusual Whales (يحتاج مفتاح مدفوع) | `modules/options_desk.py`، `modules/gex.py`، `modules/cboe_options.py`، `modules/options_flow.py` |
| بيانات السوق | OKX، Hyperliquid، Yahoo (`Y:`)، Finnhub ws، FRED، CoinMarketCap | `modules/market_cache.py`، `modules/hl_feed.py`، `modules/intermarket.py` |
| الإشارات والمراجعة | Signal ledger، school calls اليومية، brain، Journal، Strategy Lab (n≥30 شرط)، trade review | `modules/signal_ledger.py`، `modules/strategy_lab.py`، `modules/tia_*.py` |
| Spot / مخاطر | Spot desk، risk engine | `modules/spot_*.py`، `modules/tia_risk_engine.py` |
| الوكلاء | Guide (Gemini)، OpenClaw، AI Desk (13 agent، سلسلة providers) | `modules/guide_ai.py`، `../ai-desk/desk/config.py` |

### 1.2 داخل مشروع ai-desk (مستودع منفصل، GitLab `6868-group/ai-desk`)
- Agents + providers (Groq ← Gemini ← OpenRouter ← DeepSeek) وscan/alerts/backtest/record.
- استخدام: adapter للوكلاء، لا نسخ.

### 1.3 داخل مشروع X-Pics (مستودع منفصل، `6868-group/X-Pics-app`)
- لم أفحصه بالتفصيل في هذه الجلسة. مطلوب فحص قبل أي ربط.

### 1.4 الفرع الحالي للمشروع المستقل (`feat/institutional-intelligence-clean`)
- Rules، evidence contract، guard، lazy registry، jobs، CVD engine، dashboard adapter. 9 اختبارات محلية تنجح. لا CI.

---

## 2. المعمارية المقترحة (طبقات، كل طبقة تعرف حدودها)

```
[مصادر] → [Adapters للمزودين] → [Recorder/Store (خام)] → [Normalizer (موحّد + جودة)]
                                                              ↓
                              [Engines: دوال نقية تستقبل as_of فقط] → [Evidence]
                                                              ↓
                        [Confluence / Scoring: يوزن الأدلة، لا يجمع المؤشرات بالعدد]
                                                              ↓
                  [Widgets (واجهة XPiX Tab)]   [Agents adapter (AI Desk)]   [API]
```

قواعد الطبقات:
- **الخام لا يُعدَّل أبداً.** المحلّل يقرأ من المخزن ولا يكتب فيه.
- **المحرك دالة نقية:** `f(data, as_of) -> Evidence`. لا شبكة، لا وقت حقيقي داخلها.
- **الواجهة لا تحسب:** تعرض Evidence فقط.
- **الوكيل لا يملك تنفيذاً:** يقرأ Evidence ويقترح. لا أوامر.
- **التشغيل حسب الطلب:** المحرك يُحمَّل عند أول طلب (`core/registry.py`). المهام الخلفية محدودة (interval ≥ 60 ث، single-flight).

### 2.1 نقاط التكامل مع XPiX وAI Desk
| الاتجاه | الوسيلة | ملاحظة |
|---|---|---|
| II ← داشبورد (بيانات/محركات) | `adapters/dashboard.py` بالمسار `II_DASHBOARD_PATH` | قراءة فقط، لا تعديل الداشبورد |
| II → داشبورد (Tab) | صفحة/iframe يقرأ API محلي لـ II | الداشبورد يبقى بدون اعتماد صلب على II (استقلال) |
| II ↔ AI Desk | adapter يصدّر Evidence كـ tool read-only | لا مشاركة tokens؛ كل حساب يربط نفسه |

---

## 3. المدارس والعلوم: الخريطة

### 3.1 منفّذ جزئياً أو كاملاً (تطويره = تحسين لا إعادة)
Elliott، Gann (fan، square of 12)، Harmonic، Candlestick (40)، Chart patterns، Fibonacci، Ichimoku، Keltner، Supertrend، CVD، Volume profile، GEX، Deribit/DVOL، Intermarket، COT (مذكور، تحقق).

**تطوير مقترح:**
- Elliott: ربط كل سيناريو بـ invalidation (موجود) + قياس تاريخي بالـ lab على عدد كافٍ (n≥100، البند 7 في REMAINING_SCHOOLS، يحتاج موافقة المالك لأن فيه تكلفة).
- Harmonic: نفس الشيء، لم يُقَس بعد.
- Gann: Square of 9 قابل للضبط، والمدرسة الأصعب في القياس (الغرفة: "Gann hexagon / circles: no measurable rule" → تبقى خارج النطاق).

### 3.2 مدارس ناقصة مرشحة (من `SCHOOLS_MISSING_2026-11-20.md`)
الأعلى قيمة حسب الدليل ووجود البيانات عندنا:
- **Market Profile / TPO + Auction Market Theory**: يحتاج OHLCV + timestamps. مكمّل لـ Volume Profile الموجود.
- **Anchored VWAP**: بيانات موجودة، تنفيذ بسيط.
- **Seasonality**: دليل A-/B (مصدر في الملف)، بيانات تاريخية طويلة.
- **Pairs / stat-arb**: دليل A- لكن الميزة اضمحلت (نفس الملف) → قياس قبل الاعتماد.
- **Quant factors (BAB، Quality)**: يحتاج fundamentals (غير موجود) → مؤجل.
- **Turtle / Donchian**: عائلة trend-following، B، سهل التنفيذ.
- **COT**: مزيج، بيانات أسبوعية من CFTC (رسمي).
- **Breadth**: بيانات خارجية مطلوبة.
- **ML**: دليل A للأسهم المقطعية، لكن يحتاج fundamentals ووقت كبير → مؤجل.

**ممنوع:** Financial astrology (F)، Hurst cycles (C، عالي الصعوبة وبلا دليل قوي).

### 3.3 قاعدة القياس لكل مدرسة (إلزامية قبل العرض)
1. تُعرّف القاعدة بالكود (لا وصف لفظي).
2. اختبار no-lookahead.
3. باك تيست out-of-sample (IS/OOS) مع تكاليف.
4. n أقل من 30 = "not evidence" (قاعدة المالك).
5. العرض يبيّن n والـ edge بعد التكلفة، لا الربح الخام.

---

## 4. أفكار التحسين (مرتبة حسب القيمة / الجهد)

| # | الفكرة | لماذا | المصدر | الجهد |
|---|---|---|---|---|
| 1 | **Evidence board** لكل تحليل: كل مدرسة تعطي Evidence، والواجهة تعرض مصفوفة واحدة | يفصل الدليل عن التوصية (قاعدة المالك 8) | الخطة | متوسط |
| 2 | **Bar replay مع as_of**: نرجع لأي شمعة ونرى الإشارات وقتها بلا lookahead | يثبت صدق الإشارة | `COMPETITOR_GAP` #2 | متوسط |
| 3 | **باك تيست جنب كل إشارة** (n، avgR، IS/OOS) | القرار على الرقم لا الحدس | `COMPETITOR_GAP` #3 | متوسط |
| 4 | **Confluence بالوزن لا بالعدد**: كل Evidence بوزن حسب دليل المدرسة وجودة البيانات | تجميع 10 مؤشرات مترابطة = تكرار | الخطة | صغير |
| 5 | **علامة REAL / DELAYED / MOCK / CACHED** على كل رقم | صدق العرض، وCboe مثلاً delayed | الغرفة §11 | صغير |
| 6 | **Agent floor**: auditor + skeptic + "ليه مفيش صفقة" كوكلاء read-only عبر AI Desk | يكشف التحيز | `COMPETITOR_GAP` #6 | متوسط |
| 7 | **باحث فرضيات بالكلام**: يسجل الفرضية مسبقاً، يختبرها، يرفضها لو فشلت | يمنع الإفراط في الملاءمة | `COMPETITOR_GAP` #4 | كبير |
| 8 | **Widget manifest**: كل Widget ملف YAML/JSON فيه المزود والـ schema والـ TTL والترخيص | Registry قابل للتوسع بلا تعديل الواجهة | الغرفة §5 | صغير |
| 9 | **TTL cache للمزودين** مع حد يومي (قاعدة المالك: سقف يومي + cache للـ AI) | يوفر الحصة والتكلفة | `AI_INTEGRATION_PLAN` #2 | صغير |
| 10 | **Router موحّد للنماذج**: Gemini ← Claude ← Ollama محلي، بسقف | محلي = صفر تكلفة للمهام المتكررة | `AI_INTEGRATION_PLAN` #2، #5 | متوسط |

**أفكار رفضتها ولماذا:**
- Auto-trading أو أوامر من الوكيل: ممنوع (قاعدة 9 في الغرفة).
- Freqtrade/NautilusTrader بالتنفيذ الحي: خارج النطاق.
- نسخ Flowdepth أو tradoor (GPL/AGPL): لا نسخ كود؛ مرجع معماري فقط حتى مراجعة copyleft.
- Hurst، Astrology، Gann hexagon: لا قياس قابل للتحقق.

---

## 5. المزودون والبيانات (كل واحد = تحقق قبل الاعتماد)

| الفئة | مرشحون | الحالة |
|---|---|---|
| Crypto market data | OKX (مستخدم)، Hyperliquid (مستخدم)، Binance public streams، Coinbase Exchange WS | Binance/Coinbase: غير متحقق من الحدود والترخيص الحالي |
| Options | Deribit (مستخدم، public)، Cboe delayed (mock فقط)، ORATS/ThetaData/LiveVol/Tradier/Polygon | مدفوع أغلبها؛ تحقق الترخيص للعرض |
| Macro | FRED (مستخدم، يحتاج key)، ECB، World Bank، EIA، IMF، OECD، CFTC COT | رسمي، تحقق الحد والشروط |
| Equities | Alpaca Basic (IEX فقط)، Yahoo (`Y:`، بحثي)، Twelve Data | الحدود في الغرفة §6؛ Yahoo: راجع الشروط للعرض |
| Futures | CME، CQG، Rithmic، dxFeed | مدفوع + رسوم ترخيص توزيع |

**قاعدة:** أي مزود لا يدخل الإنتاج قبل: شروط الاستخدام مكتوبة، حدود الطلبات، سياسة العرض (شخصي/داخلي/تجاري)، وtest بـ mock + فحص حي واحد موثق.

---

## 6. المراحل (كل مرحلة فرع منفصل، بوابة اختبار، موافقة قبل الدمج)

| المرحلة | المحتوى | بوابة الخروج |
|---|---|---|
| **0. الحوكمة** | قواعد (موجودة)، مستودع مستقل (قرار المالك: أي حساب GitHub) | قرار المالك المكتوب |
| **1. العقود** | Evidence، guard، registry، jobs (موجود)؛ Widget manifest؛ schema المزودين | اختبارات الوحدة + مراجعة Claude 2 |
| **2. Adapters** | Adapter لكل مصدر موجود (OKX، Hyperliquid، Deribit، FRED) بتقرير جودة | mock + فحص حي واحد لكل مزود |
| **3. المحركات** | نقل/تعريف 5 محركات أولى: CVD، Volume profile، Anchored VWAP، Market Profile، GEX | قياس no-lookahead + باك تيست IS/OOS |
| **4. العرض** | Evidence board، bar replay، REAL/DELAYED label، Tab في XPiX | اختبار واجهة + فحص browser (CI معطل، يحتاج بديل) |
| **5. الوكلاء** | adapter لـ AI Desk، agent floor، router نماذج بسقف | مراجعة أمان + prompt-injection audit |
| **6. الإصدار** | دمج في main | موافقة المالك صراحةً |

---

## 7. المخاطر والتعارضات

1. **CI معطل** (حصة) — لا دمج بلا اختبارات موثقة. الحل: runner محلي أو زيادة الحصة (قرار المالك).
2. **تكرار الكود** — فرع `feat/institutional-intelligence-standalone` فيه نسخ من كود مدمج في main. لا يُدمج كما هو.
3. **الترخيص** — Flowdepth (GPL)، tradoor (AGPL)، أي upstream غير مراجع. لا نسخ.
4. **Lookahead** — أكبر خطر في الباك تيست. كل محرك يمر بـ guard واختبار.
5. **n صغير** — أي نتيجة n<30 تُعرض "not evidence".
6. **المزودون المدفوعون** — تكلفة متكررة؛ قرار المالك قبل كل اشتراك.
7. **تكلفة Lab run** (البند 7) — يحتاج موافقة صريحة.
8. **الاستقلال المزعوم** — الغرفة نفسها تقول إن المشروع لم يُفصل بعد. لا نعلن استقلالاً قبل إنشاء مستودع فعلي.

---

## 8. قرارات مطلوبة من المالك

1. حساب GitHub لإنشاء المستودع المستقل (`saudmoto6868-oss` أم `686877M`).
2. إعادة تأسيس فرع `feat/institutional-intelligence-standalone` على main، أم تركه كما هو؟
3. زيادة حصة CI أم runner محلي؟
4. موافقة تكلفة Lab run على المدارس الجديدة (البند 7).
5. أي مزود مدفوع مسموح (Unusual Whales، ORATS، Polygon…)؟
6. أسماء حسابات Claude 2 وGemini في GitLab/GitHub لدعوتهم، إن أردت.

---

## 9. ما لم يُتحقق منه (صريحاً)

- حدود وشروط أي مزود خارجي: غير متحقق في هذه الجلسة.
- X-Pics وai-desk: لم يُفحصا بالتفصيل.
- الباك تيست للمدارس الجديدة: لم يُشغَّل.
- CI الحالي: لا نتائج.
- قاعدة Fable (سؤال واحد قبل المهام الفكرية): الأداة غير متاحة في هذه الجلسة، فلم تُطبَّق.
