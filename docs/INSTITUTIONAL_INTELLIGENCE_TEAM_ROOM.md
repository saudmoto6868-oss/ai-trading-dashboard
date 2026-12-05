# 6868 Institutional Intelligence — Team Room & Complete Handoff
**آخر تحديث:** 2026-12-05  
**اللغة:** العربية أساسًا، مع أسماء التقنيات والمكونات كما هي  
**الحالة:** تأسيس وتنسيق؛ لا يوجد تصريح دمج أو نشر

> هذا الملف هو نقطة الدخول الموحدة لوكلاء ChatGPT وClaude (كل الحسابات) وGemini وأي مساهم بشري. اقرأه قبل لمس الكود. حدّثه بعد كل مهمة مع الأدلة.  
> **حدود السجل:** جُمّع هذا المستند من المحادثة الحالية والسياق السابق المتاح وسجلات المشروع والوثائق الموجودة. لا ندّعي أنه تفريغ حرفي لكل رسالة أو مرفق تاريخي؛ المحادثات القديمة الكاملة والصور والملفات التي لم تُرفق/تُسترجع ليست مضمّنة. احتفظ بالمراجع الأصلية ولا تستبدلها بهذا الملخص.

---

## 1) تكليف المالك والقرار المعماري

المالك يريد بناء **Institutional Intelligence** كمنتج مستقل تحت منظومة ومجموعة `6868-group`، مع واجهة/Tab داخل XPiX/XBX، وليس مجرد صفحة محصورة داخل Dashboard.

### القرار المعتمد
- **Institutional Intelligence:** مشروع مستقل يمتلك محركات التحليل المؤسسي، سجل الأدوات والمزودين، التحليلات، Widgets، عقود البيانات، واختبارات الجودة.
- **XPiX / XBX:** مصدر تكامل لبيانات السوق ومحركات التداول الحالية (Order Flow، Options، GEX، Spot، Strategy Lab وغيرها). لا نكرر الموجود.
- **AI Desk:** مصدر تكامل لوكلاء الذكاء الاصطناعي والتنسيق وSkills وMCP. لا نبني Orchestrator مكررًا.
- **Shared Contracts / APIs / Adapters:** طبقة تكامل موحدة. الاستقلال يعني عدم وجود اعتماد تشغيلي إجباري متبادل؛ تعطل XBX أو AI Desk لا يجب أن يُسقط النواة المستقلة.
- **واجهة XPiX/XBX:** تعرض Institutional Intelligence كـTab/مدخل للمشروع المستقل.
- لا نسخ عشوائي، لا نقل قبل جرد الاعتماديات، ولا حذف أو إعادة بناء الموجود.

### رسم معماري
```text
6868-group
├── Institutional Intelligence (standalone product)
│   ├── Provider Registry + Ingestion + Recorder
│   ├── Normalization + Evidence Contracts
│   ├── Analytics Engines + Confluence
│   ├── Widget Registry / Factory
│   ├── Research & Model Evaluation
│   └── APIs / Adapters
├── XPiX / XBX
│   ├── Market feeds + Order Flow + Options + GEX
│   ├── Spot / Strategy Lab / Journal / Risk
│   └── Institutional Intelligence Tab (integration surface)
└── AI Desk
    ├── Agent orchestration
    ├── Skills / MCP / tool permissions
    └── Research, code review, validation agents
```

## 2) حالة المستودع والفروع

### GitLab الحالي
- المجموعة: `6868-group`
- المشروع الحالي: `6868-group/ai-trading-dashboard`
- Project ID: `88622818`
- الفرع الأساسي المرجعي: `feat/institutional-intelligence-workspace`
- الفرع الجديد المنشأ في 2026-12-05: `feat/institutional-intelligence-standalone`
- رابط الفرع الجديد: https://gitlab.com/6868-group/ai-trading-dashboard/-/tree/feat/institutional-intelligence-standalone
- commit نقطة البداية: `755293c88ce7ae9492f0be753e6c0bc279c1f002`
- Draft MR السابق: !102 — https://gitlab.com/6868-group/ai-trading-dashboard/-/merge_requests/102

**مهم:** الفرع الجديد ما زال داخل مستودع ai-trading-dashboard؛ لم يُنشأ بعد مستودع مستقل لـ Institutional Intelligence. إنشاء GitHub repo مستقل لم يكتمل. لا تدّعوا وجوده أو مزامنته قبل إنشائه والتحقق منه.

### حالة MR !102
- Draft ومفتوح، غير مدموج وغير منشور.
- الصفحة 24 أضيفت ككتالوج/سجل أولي فقط، وليست محركات حية.
- CI pipeline IDs: `3157995536`, `3157996258`, `3157996526`, `3157997698` فشلت قبل بدء jobs بسبب `ci_quota_exceeded`.
- لم تُشغّل اختبارات الوحدة أو Streamlit AppTest أو browser/mobile regression لهذا التغيير. فشل quota ليس فشل كود ولا نجاح اختبار.
- لا دمج قبل استعادة CI أو تشغيل اختبارات مكافئة موثقة ومراجعة التغييرات.

### ما أُضيف في الفرع السابق
- `modules/institutional_intelligence/__init__.py`
- `modules/institutional_intelligence/catalog.py`
- `modules/institutional_intelligence_page.py`
- `tests/test_institutional_intelligence_catalog.py`
- `docs/INSTITUTIONAL_INTELLIGENCE_WORKSPACE.md`
- `docs/institutional-intelligence/ARCHITECTURE.md`
- `docs/institutional-intelligence/TOOL_AND_PROVIDER_MATRIX.md`
- `docs/institutional-intelligence/OPEN_SOURCE_AND_AI_CATALOG.md`
- `docs/institutional-intelligence/ROADMAP.md`

Page index 24 أُضيف بعد TIA index 12 مع الحفاظ على indexes الحالية. الأقسام: Overview، Schools & Engines، Widget Catalog، Data Providers، Platforms & Open Source، AI Models & Agents، Skills & Plugins، Implementation Roadmap.

كتالوج النسخة الأولية: 15 مدرسة تحليلية، 24 مواصفة Widget، 22 سجل Provider، 21 منصة/مشروع مفتوح، 5 مرشحي time-series models، 16 Skill/Plugin/MCP integration، و10 أدوار Agents. هذه أعداد سجلات كتالوج وليست تكاملات حية.

---

## 3) الموجود في XPiX/XBX — إعادة استخدام قبل الإضافة

### صفحات/مساحات قائمة
- Workspace: page index 0.
- TIA / Trade Intelligence Director: page index 12؛ مساحة أوسع للإدارة/التوجيه وليست نفس المعمل المتخصص.
- Options & Macro: page index 16.
- Trade Intelligence Center: page index 17.
- Institutional Intelligence prototype: page index 24 في الفرع المذكور.
- لا تغيّر ترتيب أو indexes الصفحات الحالية من غير مراجعة.

### وحدات ومحركات موجودة
- Workspace shell: `modules/workspace_app.html` ومكونات Workspace الفرعية.
- OKX وHyperliquid feeds.
- `modules/options_desk.py`: Deribit BTC/ETH public options وDVOL.
- `modules/cboe_options.py`: parser لبيانات Cboe JSON متأخرة وغير موثقة رسميًا؛ mock-tested، وليس live-verified؛ التأخير المشار إليه نحو 15 دقيقة.
- `modules/gex.py`: تقدير GEX؛ إشارة dealer sign افتراض وليست حقيقة مؤكدة.
- `modules/options_flow.py`: عميل Unusual Whales؛ يتطلب مفتاحًا مدفوعًا والتحقق من API حي.
- `modules/own_orderflow.py`, `modules/orderflow_panel.py`, `modules/flow_manual.py`.
- FRED / CoinMarketCap / intermarket.
- Risk / Journal / Strategy Lab / Academy.
- `modules/tia_page.py`: TIA Director؛ لا تكرر مسؤولياته.

### توجيه إعادة الاستخدام
اكتب Adapter أو contract حول الوحدة القائمة بدل نسخ منطقها. قبل الربط افحص الواجهات والاختبارات وحالة البيانات والتراخيص. ميّز بين live، delayed، cached، mock، manual، estimated، unavailable.

---

## 4) المدارس والأساليب التحليلية المطلوبة

هذه قائمة نطاق التحليل المطلوب، وليست ادعاء بأن كل مدرسة لها محرك جاهز:

1. Order Flow.
2. Liquidity / Market Microstructure.
3. Volume Profile / Auction Market Theory / TPO.
4. Options / Dealer Positioning / Gamma Exposure.
5. ICT / SMC.
6. VWAP / Execution.
7. Quantitative Analysis.
8. Macro / Intermarket.
9. Positioning / Sentiment.
10. Elliott Wave / Gann / Harmonic.
11. Portfolio / Risk.
12. Price Action.
13. Wyckoff.
14. Market Making / Dealer Hedging.
15. Statistical Arbitrage.

المطلوب أن تنتج كل مدرسة أدلة قابلة للتفسير: inputs، timeframe، source، assumptions، confidence/quality، invalidation، ووقت صلاحية النتيجة.

---

## 5) Widget backlog — 24 مواصفة أولية

هذه فئات/مواصفات يجب مراجعة الموجود منها أولًا وعدم افتراض أنها Widgets منفذة:
- Market Regime / Intermarket Dashboard.
- Liquidity Heatmap.
- Order Book / DOM.
- Time & Sales.
- Footprint / Bid-Ask Delta.
- CVD.
- Volume Profile / Session Profile.
- TPO / Market Profile.
- VWAP / Anchored VWAP.
- Options Chain.
- Options Flow.
- GEX / Gamma Levels.
- Dealer Positioning.
- Volatility Surface / Skew / Term Structure.
- Open Interest / OI Changes.
- Liquidation Map.
- Funding / Basis.
- COT Positioning.
- Macro Calendar / Event Risk.
- Correlation Matrix.
- Relative Strength / Sector Rotation.
- Quant Factor / Signal Monitor.
- Backtest & Walk-forward Report.
- Confluence / Evidence Board.

لكل Widget: owner engine، provider، schema، latency، freshness، coverage، licensing، tests، UI state، empty/error state، وlink إلى المصدر.

---

## 6) مزودو البيانات والمنصات — الجرد الأولي

### مستخدمون أو موجودون في المشروع
- OKX — feeds وOrder Book/market data.
- Hyperliquid — feeds.
- Deribit — public BTC/ETH options وDVOL.
- Cboe delayed parser — غير رسمي/غير موثق، delayed، غير live-verified.
- Unusual Whales — client موجود؛ paid key وlive validation مطلوبان.
- FRED — بيانات اقتصادية؛ API key مطلوب حتى لو الخدمة الأساسية مجانية.
- CoinMarketCap — موجود في intermarket.
- Yahoo Finance / yfinance — استخدامات بحثية/تاريخية؛ راجع شروط الاستخدام والموثوقية قبل عرض تجاري.

### مصادر/مزودون مرشحون — تحقق قبل الاعتماد
- Binance public market streams (trades/depth).
- Coinbase Exchange WebSocket (Level 2/matches).
- Bybit، Kraken، Gate.io، Bitget.
- CCXT كطبقة توحيد exchange APIs؛ ليس مصدر بيانات مستقل.
- Alpaca Basic — الخطة المجانية محدودة؛ equities عبر IEX وoptions indicative حسب الخطة/المنتج، ليست consolidated tape أو OPRA كاملة.
- Twelve Data — Basic free limits المذكورة: 8 API credits/min و800/day و8 trial WS؛ شروط الاستخدام الشخصي/الداخلي مهمة، لا تفترض السماح بعرض تجاري للعملاء.
- CoinGecko.
- DefiLlama.
- CFTC COT.
- ECB، World Bank، EIA، IMF، OECD.
- CME، CQG، Rithmic، dxFeed — راجع رسوم الترخيص والتوزيع.
- Tradier، Massive/Polygon، ORATS، ThetaData، Cboe LiveVol — مرشحو خيارات مدفوعة/تجارية.

### حقائق تحقق سابقة — لا تُعمّم خارج سياقها
- Binance public market streams توفر بيانات سوق عامة عبر WebSocket؛ راجع وثائق stream الحالية.
- Coinbase Exchange WS يشمل Level 2 وmatches؛ توجد حدود اشتراك/مستويات خدمة.
- Alpaca Basic ليست تغطية كاملة للسوق الأمريكي.
- FRED API يتطلب API key.
- أي free tier لا يعني تلقائيًا commercial display أو redistribution rights.

### مراجع وروابط رسمية أولية
- Binance WS: https://developers.binance.info/en/docs/catalog/core-trading-spot-trading/api/ws-streams/~
- Coinbase WS: https://help.coinbase.com/en/developer-platform/websocket-feeds/exchange
- Coinbase market-data connections: https://help.coinbase.com/en/exchange/managing-my-account/market-data-connections
- Deribit API: https://docs.deribit.com/
- Alpaca market data: https://docs.alpaca.markets/us/v1.1/docs/about-market-data-api
- Twelve Data pricing: https://twelvedata.com/pricing
- FRED API key: https://fred.stlouisfed.org/docs/api/fred/v2/api_key.html
- CFTC COT: https://www.cftc.gov/MarketReports/CommitmentsofTraders/index.htm

---

## 7) Open-source charting, trading & quant projects

### مرشحو استخدام/تقييم
- **OpenAlgo Charts** — Apache-2.0 وفق المراجعة السابقة؛ مرشح أول لنموذج chart engine؛ يتضمن Footprint/Volume Profile/TPO/CVD/DOM. تنبيه upstream: footprint trade-level يحتاج trades bid/ask-by-trade وتسجيل تاريخي recorder؛ لا تعتبر historical footprint متاحًا بلا recorder.
- **Lightweight Charts** — charting library؛ راجع license/version ومتطلبات features.
- **KLineChart** — charting library مرشح.
- **TradeCanvas** — research lead، لم يُتحقق من exact upstream/license في المراجعة.
- **OpenChart** — research lead، غير متحقق.
- **tradoor terminal** — AGPL-3.0 وفق الفحص السابق؛ Rust/WASM/WebGL2 crypto terminal؛ مرجع معماري فقط لحين مراجعة copyleft.
- **Flowdepth** — GPL-3.0-or-later وفق الفحص السابق؛ Rust desktop، L2 heatmap/Footprint/DOM/VP/CVD/GEX؛ مرجع معماري فقط لحين مراجعة copyleft.
- **Order Flow Screener** — تحقق من repo والـ license والاعتماديات قبل الاستخدام.
- **NautilusTrader** — event-driven trading/backtesting infrastructure.
- **OpenBB** — financial data/research platform.
- **QuantLib** — quantitative finance library.
- **vectorbt** — vectorized backtesting/research.
- **Backtrader** — backtesting/trading framework.
- **Freqtrade** — crypto trading bot/backtesting framework؛ لا تفعّل live execution في هذا المشروع.

### Research leads إضافية
- GammaGrid / GEX tracker.
- Kairos.
- OpenAlgo Options.
- أي مستودع إضافي من GitHub topic order-flow يجب أن يُراجع واحدًا واحدًا.

### سياسة الترخيص
سجّل لكل dependency: upstream URL، exact version/commit، SPDX license، transitive dependencies، commercial use، SaaS/network copyleft implications، attribution، notices، security advisories. لا تنسخ AGPL/GPL code إلى منتج مغلق قبل مراجعة قانونية/ترخيصية. يمكن دراسة architecture دون نسخ الكود.

---

## 8) AI models وTime-series candidates

### نماذج/عائلات ذكرت سابقًا
- Chronos-2.
- TimesFM 2.5.
- Kronos.
- Moirai.
- TiRex.
- Qwen.
- Llama 3.
- Jais.
- Gemini عبر AI Studio.
- Ollama لتشغيل نماذج محلية.

يجب تقييم النماذج حسب: license/weights، العربية واللهجات، inference cost، hardware footprint، context، tool calling، time-series horizon، calibration، probabilistic forecasts، leakage controls، reproducibility. لا تعتبر أي model candidate معتمدًا قبل benchmark على بيانات زمنية مقسمة زمنيًا وout-of-sample.

### أدوات ووكلاء AI / Agent frameworks المذكورة
- OpenBot — https://github.com/CopilotKit/OpenBot
- OpenFuse — https://github.com/CopilotKit/openfuse (ذُكر كـ Alpha في نقاش سابق؛ تحقق من الحالة الحالية)
- OpenDots — https://github.com/CopilotKit/OpenDots
- OpenDuet — https://github.com/CopilotKit/OpenDuet
- Hermes Agent — https://github.com/NousResearch/hermes-agent
- Agent Zero — https://github.com/agent0ai/agent-zero
- Hugging Face smolagents — https://github.com/huggingface/smolagents
- LangGraph.
- CrewAI.
- Agno.
- Letta.
- Pydantic AI.
- Deep Agents.
- OpenHands.
- Aider.
- Continue.

هذه قائمة خيارات/أبحاث وليست قائمة مثبتة التثبيت. راجع نشاط المستودع، الترخيص، الصلاحيات، sandbox، secret handling، tool approvals، persistence، ومخاطر prompt injection قبل التشغيل.

---

## 9) Skills / Plugins / MCP / Integrations

### عناصر تكامل معروفة أو مطلوبة
- CCXT adapter / CCXT MCP-style server.
- OpenBB / financial research MCP.
- Unusual Whales API connector (paid/unverified).
- GitHub connector وGitLab connector (source control؛ لا يوفران market data).
- Hugging Face Hub.
- FRED provider skill.
- Financial Data MCP (research lead؛ تحقق من المصدر والـ license).
- OpenMarkets / market-research MCP (research lead؛ تحقق).
- Optional options research plugin.

### Skills مقترحة حسب الوظيفة
- Data Steward: schema, lineage, freshness, licensing, validation.
- Order Flow Analyst.
- Options Intelligence.
- Quant Validation / Backtest Auditor.
- Macro Regime Analyst.
- Risk & Portfolio Analyst.
- Data & License Audit.
- Widget Publishing / QA.
- Research Librarian / Source Verifier.
- Security Reviewer / Prompt-Injection Auditor.

### قواعد MCP
- least privilege، read-only افتراضيًا.
- فصل أدوات البحث عن أدوات الكتابة/التنفيذ.
- لا secrets داخل prompts أو Git.
- سجل كل tool call ووقت ومصدر ونتيجة.
- لا تسمح لوكيل خارجي بتشغيل أوامر أو نشر/دمج دون موافقة مالك واضحة.
- كل وكيل يربط حسابه بنفسه؛ لا مشاركة login أو tokens بين Claude/Gemini/ChatGPT.

---

## 10) Agent team — الأدوار المقترحة

الأدوار العشرة في الكتالوج تُنظّم كالتالي (يمكن توزيع أكثر من دور على حساب واحد):
1. Lead Architect / Integrator — يملك architecture وcontracts والتنسيق.
2. Market Data Engineer — ingestion, websockets, recorder, backfill.
3. Order Flow & Microstructure Analyst — DOM, trades, footprint, liquidity.
4. Options & Volatility Analyst — chain, IV, skew, OI, GEX.
5. Macro & Intermarket Analyst — FRED, events, cross-asset.
6. Quant Researcher — factors, statistical tests, model research.
7. Backtest & Validation Auditor — OOS, walk-forward, leakage, costs.
8. Open-source & License Scout — repo audit, license, dependency review.
9. AI Agent / MCP Engineer — skills, orchestration, connectors, permissions.
10. UI / Widget Engineer — registry, charts, state, accessibility, performance.

### توزيع مبدئي للحسابات
- ChatGPT Lead: تنسيق، توحيد قرارات، integration review، تحديث غرفة الاجتماعات.
- Claude Agent 1: architecture/codebase audit وخطة التنفيذ.
- Claude Agent 2: code review/tests/security/bug finding.
- Gemini Agent: open-source/provider/model research والتحقق من الروابط والتراخيص.
- المالك: اعتماد الصلاحيات، القرارات النهائية، الدمج والنشر والإنفاق.

لا تفترض أن الحسابات الخارجية انضمت أو أنها تملك وصولًا. يجب دعوة GitHub/GitLab usernames/emails فعليًا ومنح أقل صلاحية لازمة بعد تأكيد المالك.

---

## 11) Evidence contract & architecture layers

### طبقات النظام
1. Workspace shell / integration surface.
2. Provider registry.
3. Ingestion: REST / WebSocket / reconnect / backfill / recorder.
4. Normalization.
5. Analytics engines.
6. Evidence and provenance contract.
7. Confluence / signal arbitration.
8. Widget registry / factory.
9. Agents / MCP orchestration.
10. Replay, monitoring, audit, tests.

### Evidence contract — minimum fields
- provider/source ID.
- instrument/symbol + venue.
- event timestamp وreceived timestamp.
- timeframe / granularity.
- units/currency.
- coverage / depth.
- delay class (live/delayed/unknown).
- sequence / gap detection.
- freshness / stale flag.
- quality status.
- assumptions / estimated-vs-observed.
- license/usage class.
- engine version.
- input snapshot / reproducibility key.

### قواعد صارمة
- no lookahead / no future leakage.
- no repainting أو توضيح أي provisional/revisable state.
- replay determinism.
- فصل raw data عن derived analytics.
- رسوم وslippage وfunding/borrow costs في backtests.
- OOS وwalk-forward وrobustness.
- إظهار stale/delayed/offline/mock بوضوح.
- لا auto order placement في Institutional Intelligence.
- لا توصية تبدو مؤكدة دون أدلة ومخاطر وحدود صلاحية.

---

## 12) خطة التنفيذ المقترحة

### Phase 0 — Governance & repository
- إنشاء repo مستقل تحت 6868-group (GitLab) ومرآة GitHub بعد اختيار الحساب والاسم.
- تثبيت ownership، branch protection، CODEOWNERS، PR/MR template، labels، secrets policy.
- توثيق العلاقة بين repo المستقل وXBX وAI Desk.
- نقل/استخراج الملفات تدريجيًا بعد dependency map.

### Phase 1 — Core contracts
- Provider registry + canonical schemas.
- adapter interface.
- evidence contract.
- data-quality/freshness state.
- fixture/replay tests.

### Phase 2 — First live/verified data adapters
- ابدأ بمصادر موجودة ومسموح استخدامها: OKX/Hyperliquid/Deribit/FRED حسب الوضع الفعلي.
- تحقق من كل مصدر live، limits، reconnect، backfill، license.
- لا تعلن دعمًا حيًا إلا مع evidence.

### Phase 3 — Core analytics
- Order Flow / Liquidity.
- Volume Profile / TPO.
- Options / IV / OI / GEX (مع فصل observed عن estimated).
- Macro / Intermarket.
- Quant / validation.

### Phase 4 — Widget registry & UI
- Widget manifest موحد.
- loading / empty / stale / delayed / error states.
- reusable widgets in XBX without tight coupling.
- chart-engine prototype: ابدأ بمقارنة OpenAlgo Charts وLightweight Charts وKLineChart؛ license/feature audit أولًا.

### Phase 5 — AI agents & MCP
- read-only research agents أولًا.
- tool permission scopes.
- citations/provenance.
- human approval gates.
- audit log.

### Phase 6 — Validation & release
- unit/integration/replay tests.
- AppTest/browser/mobile checks.
- data-provider live smoke tests.
- security and license audit.
- MR review and owner approval.
- release only after evidence is attached.

---

## 13) Collaboration protocol — غرفة الاجتماعات

كل وكيل يبدأ بالرسالة التالية في غرفة الاجتماعات أو PR:
```text
[AGENT CHECK-IN]
Agent:
Date/time:
Task:
Branch:
Files inspected:
Existing components to reuse:
Planned changes:
Potential conflicts:
Tests/evidence:
Questions/blockers:
```

وعند الانتهاء:
```text
[AGENT HANDOFF]
Agent:
Branch / PR:
Summary:
Files changed:
Tests actually run:
Mock vs live:
Evidence / links:
Risks:
Remaining work:
Recommended next owner:
```

### قواعد منع التعارض
- مهمة واحدة ومالك واحد لكل مجموعة ملفات.
- لا تعمل على نفس الملفات بالتوازي دون تنسيق.
- لا تغيّر API/schema دون تحديث contract وطلب مراجعة.
- لا تدمج فرع وكيل آخر أو تعيد كتابة ملفه.
- كل claim لازم يكون له evidence أو label واضح (unverified/inferred).
- حدّث هذا الملف و`docs/WHITEBOARD.md` و`docs/ACTIVITY_LOG.md` بعد كل إنجاز.

---

## 14) Prompt موحد لإرساله إلى Claude 1 وClaude 2 وGemini

انسخ النص التالي كما هو لكل وكيل:

> أنت عضو في فريق 6868 Institutional Intelligence. اقرأ أولًا `docs/INSTITUTIONAL_INTELLIGENCE_TEAM_ROOM.md` كاملًا، ثم `docs/MEETING_ROOM.md` و`docs/WHITEBOARD.md` والوثائق المشار إليها.
>
> المشروع منتج مستقل داخل 6868-group، يتكامل مع XPiX/XBX للبيانات والتحليلات السوقية ومع AI Desk للوكلاء وSkills وMCP. لا تنشئ نسخة مكررة من وظائف قائمة. افحص المستودعات والفروع الحالية قبل أي تغيير.
>
> لا تعدّل main مباشرة. استخدم فرعًا مستقلًا ومهمة محددة. لا تحذف أو تستبدل كودًا قائمًا. لا تشارك أسرارًا أو Tokens. لا تشغّل تداولًا حقيقيًا أو تنشر أو تدمج. لا تعتبر mock tests دليلًا على live behavior.
>
> ابدأ بتقرير audit فقط: ما الموجود؟ ما الناقص؟ ما الذي يمكن إعادة استخدامه؟ ما الأدوات/المصادر التي تحققت منها؟ ما التراخيص والقيود؟ ما التعارضات؟ اقترح مهمة واحدة محددة لا تتعارض مع عمل الآخرين. انتظر تنسيق Lead/المالك قبل تعديل الملفات.
>
> عند كل نتيجة، أرفق الملفات والروابط والاختبارات الفعلية وحالة البيانات (mock/live/delayed) والمخاطر. حدّث غرفة الاجتماعات وسجل النشاط بعد الاتفاق على التغيير.

### تخصص كل نسخة
- **Claude 1:** ركّز على architecture، repository/dependency audit، extraction plan، contracts.
- **Claude 2:** ركّز على code review، tests، security، performance، regression/conflicts.
- **Gemini:** ركّز على research: upstream repos، data vendors، model candidates، exact licenses، free-tier terms، official docs. لا تنسخ claims غير متحققة.

---

## 15) Open decisions / blockers

1. اسم ومالك المستودع المستقل على GitHub لم يُحسما بعد.
2. GitHub account الذي سيُنشأ عليه repo: يوجد حسابان متصلان (`saudmoto6868-oss` و`686877M`) ويجب أن يحدد المالك الحساب المقصود.
3. أسماء GitHub/GitLab usernames أو emails لحسابات Claude/Gemini غير متوفرة؛ لا يمكن دعوتهم حتى يقدمها المالك.
4. لا توجد مشاركة تلقائية بين المحادثات أو الحسابات لمجرد إرسال prompt؛ يجب تفعيل repo access وconnectors لكل حساب.
5. تحديد هل GitLab هو canonical source of truth وGitHub mirror، أم GitHub هو canonical. التوصية المؤقتة: لا تخلق مصدرين متنافسين؛ اختر واحدًا canonical وسجّل المزامنة.
6. CI quota في GitLab كان يمنع تشغيل jobs في MR !102.
7. Cboe parser وUnusual Whales وresearch leads بحاجة تحقق حي/قانوني/ترخيصي.
8. التراخيص AGPL/GPL تحتاج مراجعة قبل أي دمج في منتج مغلق.

---

## 16) تحديثات وسجل قرارات مختصر

- 2026-11-09: توثيق توجه XPIX المستقل وTIA/6868 Capital، وسبعة أدوار Agent أولية: Architect، Market Intelligence، Technical Intelligence، Order Flow & Liquidity، Strategy Lab، Quant/Validation/Risk، Trade Review/Decision. عقود Claude/Grok في MR !16 ونتائج الوكلاء في !18؛ Intelligence Director وOptions/GEX وMacro Regime وBacktesting وKnowledge Registry وAcademy وMeeting Room.
- 2026-11-24: جرد OpenBot/OpenFuse/OpenDots/OpenDuet/Hermes Agent/Agent Zero/smolagents/LangGraph/CrewAI/Agno/Letta/Pydantic AI/Deep Agents/OpenHands/Aider/Continue. طُرح OSCL كمكتبة مفتوحة مشتركة داخل 6868-group.
- 2026-12-05: تأسيس Institutional Intelligence ككتالوج أولي في XPiX page 24 على فرع مستقل؛ 15 مدرسة و24 Widget و22 Provider و21 OSS/platform و5 model candidates و16 integrations و10 agent roles.
- 2026-12-05: قرار المالك: تحويله إلى مشروع مستقل تحت 6868-group مع Tab تكامل داخل XPiX/XBX، والاستفادة من AI Desk عبر APIs/adapters.
- 2026-12-05: إنشاء الفرع `feat/institutional-intelligence-standalone` من الفرع السابق. لا يوجد repo مستقل أو collaborator invites حتى الآن.

---

## 17) مصادر المشروع التي يجب قراءتها قبل أي تنفيذ

- `docs/MEETING_ROOM.md`
- `docs/WHITEBOARD.md`
- `docs/ACTIVITY_LOG.md`
- `docs/INSTITUTIONAL_INTELLIGENCE_WORKSPACE.md`
- `docs/institutional-intelligence/ARCHITECTURE.md`
- `docs/institutional-intelligence/TOOL_AND_PROVIDER_MATRIX.md`
- `docs/institutional-intelligence/OPEN_SOURCE_AND_AI_CATALOG.md`
- `docs/institutional-intelligence/ROADMAP.md`
- `docs/INSTITUTIONAL_FOUNDATIONS.md`
- `docs/MEETING_AI_TRENDS_TOOLS.md`
- `docs/MEETING_BOTS_JARVIS_HERMES.md`

**تعليمات ختامية:** هذا الملف وثيقة تسليم حيّة وليس بديلًا عن قراءة الكود والمصادر الأصلية. كل وكيل مسؤول عن التحقق من حالة الأدوات والأسعار والتراخيص والـ APIs وقت التنفيذ. لا تُحوّل أي بند بحثي إلى حقيقة تشغيلية دون دليل.
