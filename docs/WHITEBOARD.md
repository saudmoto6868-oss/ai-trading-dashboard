# اللوحة (Whiteboard)

## الآن / التركيز

1. **محضر 4 — ترندات وأدوات AI:** `docs/MEETING_AI_TRENDS_TOOLS.md` (أمر مالك — ابدأوا الشغل)  
2. محضر 3 تنبيهات/Setup: `docs/MEETING_ALERTS_SETUP.md`  
3. أكاديمية: `docs/academy/` · `docs/MEETING_ACADEMY.md`

## تغييرات الحالة
- 2026-10-19 — تم إنشاء اللوحة.
- 2026-11-04 — Item 27 (Prop Firms page 10) مكتملة. راجع MEETING_ROOM.md للتفاصيل.
- 2026-11-06 — Item 29 (ويدجت تصنيف الصفقات `tclass`) خلص، mock-tested only. فرع `claude/trade-classification-scalp-swing-o4s4vh`.

| 29 | ويدجت تصنيف الصفقات (سكالب/سوينج + ارتداد بالنقاط) | A | Claude Code (سعود) | **خلص (mock)** | 2026-11-06 | `modules/ws/24b_tclass.js`. محتاج من المالك: تجربة على أسعار حقيقية + تأكيد حجم النقطة لكل سوق. |
| 27 | Prop Firms tracker — page 10 | A | Claude Code (سعود) | **خلص** | 2026-11-04 | `modules/prop_firms.py` + main.py + i18n. أمر للمالك: أضف تواريخ Ignite وPhoenix عبر Edit. |

| 7 | Order Flow: سجل العمق التاريخي وتغطية 30s/1m/5m/15m/1H | A | ChatGPT | شغال | 2026-10-22 | PR #63 مسودة: إصلاح حد حفظ 7 أيام، فجوة حفظ 1–3 ساعات، تحميل التاريخ قبل الرسم ورسالة النطاق الفارغ. اكتشاف: مصدر الدفتر الحالي REST polling 1.5s مع cache 10s؛ وضع WebSocket تاريخي مستقل ما زال مطلوبًا. لا دمج/نشر. |

| 8 | تفادي إيقاف OKX WebSocket port 8443 | A | ChatGPT | خلص | 2026-10-22 | الافتراضي تغيّر إلى WSS على 443؛ OKX أعلنت توقف 8443 في 2026-10-31. راجع أي CFG.wsBase مخصص قبل الإطلاق. ضمن PR #63، دون دمج/نشر. |
| 7 | إصلاح Order Flow داخل العمود المخصص | A | ChatGPT + Claude review | شغال | 2026-10-22 | PR #67؛ CI الأولي ناجح، أضيفت assertions لمسار paintCol بعد مراجعة Claude؛ متبقي CI بعد آخر commit واختبار متصفح/OKX. لا merge/deploy. |
## من محضر الترندات (مفتوح)

- [ ] M1 تعليقات الفريق  
- [ ] M2 اختيار فئة للتعمق  
- [ ] M3 جدول مقارنة أدوات  
- [ ] M4 قائمة رفض  
- [ ] M5 ربط لاحق بالمشروع فقط بأمر جديد


| 30 | TIA institutional terminal — parent-company layer | A | ChatGPT | شغال — branch only | 2026-11-09 | `team/tia-intelligence-terminal-2026-11-09`; page index 12 placed between Radar and Workspace; first shell + foundation spec. Review requested; no merge/deploy. |
| 31 | سرعة مكتب التداول + TIA: cache فشل + قاطع دائرة للمصادر (شامل Biquote) + TIA Markets tab + مدارس المكتب في TIA + سجل تشغيل Director | A | Claude Code (سعود) | **شغال — mock-tested only** | 2026-11-17 | `modules/market_cache.py` (negative cache 30 ث، breaker 3 فشل → 120 ث، لا retry لمصدر موقوف)، `yahoo_feed` يرمي ConnectionError، `modules/market_map_view.py` (نُقل من main.py)، TIA: تبويب Markets + fh_token. قياس AppTest بشبكة مقفولة: Radar 114→3 طلب، Spot 225→71. المدارس: `tia_intelligence._schools` (spot_plan على 1D/1W/1M) وبتتعرض كبلوك منفصل ومش بتغير الـ stance. السجل: `data/tia/director_log.jsonl` (git-ignored). الـ holdings من الـ ledger بتتقرأ read-only (`_holdings`، كاش 5 دقايق) وبتظهر تحت الـ Director. الأخبار العامة وصلت لـ Workspace بتاع TIA (`_tia_news`، نفس feed المكتب، كاش 5 دقايق). لسه ناقص: الكاليندر والماكرو والأسهم (دوالها في main.py)، وحكم على الدقة. محتاج قياس على الشبكة الحقيقية. |


| 32 | نواة Order Flow مستقلة (Volume Profile/Delta + Absorption + Order Blocks + Targets) | A | ChatGPT | MR !91 — تحقق محلي مؤقت 12/12؛ CI محجوب بحصة GitLab | 2026-12-04 | `modules/own_orderflow.py`, `tests/test_own_orderflow.py`; لا تعديل Workspace/Footprint؛ لا OKX حي ولا lab؛ لا تعتبر النتائج edge مثبتة. MR !91 ما زال مفتوحًا؛ محاولة الدمج أعادت HTTP 405 من GitLab. CI quota blocked. |

| 33 | XPiX Institutional Intelligence Workspace — page 24 | A | ChatGPT | **شغال — Draft MR !102** | 2026-12-05 | Branch feat/institutional-intelligence-workspace؛ 15 مدرسة، 24 Widget، 22 Provider، 21 منصة/OSS، 5 نماذج، 16 Skill/Plugin/MCP، 10 Agents. مقارنة الموجود والجديد وخطة التنفيذ. CI pipeline 3157996526 فشل قبل تشغيل jobs بسبب ci_quota_exceeded؛ الاختبارات وAppTest لم تُشغّل بعد. لا دمج/نشر. |
