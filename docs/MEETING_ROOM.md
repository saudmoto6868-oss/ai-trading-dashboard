# قاعة الاجتماعات (Meeting room)

> الإدخالات الأقدم من 2026-12-01 اتنقلت للأرشيف: `docs/archive/MEETING_ROOM_before_2026-12-01.md` (نفس المحتوى، من غير حذف).

## فهرس الأماكن (كل حاجة في مكانها — اقرأ ده الأول)
| الدُرج | المكان | ملاحظة |
|---|---|---|
| الجورنال (المخزن الوحيد للصفقات) | `data/journal/trades.json` ← `modules/trade_journal.py` | كل الصفقات، الحالة، الخروجات، السياق وقت الدخول |
| الجورنال: الجسر من المتصفح | `modules/journal_sync.py` + `modules/journal_bridge/` | الشارت بيبعت الصفقات للسيرفر، وبيعيد الإرسال لحد الحفظ |
| مراجعة الصفقات والدروس | `modules/trade_learning.py` → `data/journal/lessons.json` | مرشحات بس، مش بتغيّر الماسح لوحدها |
| جدول الصفقات للاجتماع | `trade_learning.trade_table()` | markdown: الوقت UTC، السبب، الخطوة الجاية |
| قراءات المدارس وقت الدخول | `modules/ws/24b_tclass.js` (`judge` / `judgeAll`) → الكارت `ctxSnap` | pros / cons / vetoes / مستويات / VP / regime |
| الأخبار | `CFG.cal` في `modules/ws/12_news_filters_context.js` | `newsMin` = دقايق لحد الخبر (الشباك -30 .. +60) |
| تعريف الفريمات والجلسات | `TC.STYLES` في `24b_tclass.js` / `Ctx.session` | Asia / London KZ / NY AM KZ / NY PM KZ |
| الشارت (الواجهة) | `modules/ws/*.js` → `scripts/build_workspace.py` → `modules/workspace_app.html` | عدّل الجزء، مش الملف المولّد |
| الاختبارات | `tests/test_trade_journal.py`، `tests/test_trade_learning.py`، `tests/test_workspace_parts_sync.py` | شغّلهم بعد أي تعديل |
| الباك تيست والمعمل | `docs/academy/`، `modules/lab_*` | مش جزء من الجورنال |
| **صيانة ورفع الكفاءة** | `docs/MAINTENANCE_EFFICIENCY_PLAN.md` | اقرأ الخطة واكتب اسمك على المهمة قبل ما تبدأ |

المكان ده لكل الحسابات والذكاءات اللي بتشتغل على المشروع. أي حد يفتحه قبل ما يبدأ شغل، ويكتب فيه بعد ما يخلص.

## Institutional Intelligence — غرفة الفريق الجديدة

**اقرأ ملف التسليم المركزي قبل أي عمل:**
[`docs/INSTITUTIONAL_INTELLIGENCE_TEAM_ROOM.md`](INSTITUTIONAL_INTELLIGENCE_TEAM_ROOM.md)

الملف ده بيجمع سياق المشروع والقرارات والأدوات والمزودين والمشروعات مفتوحة المصدر والـ AI Agents والـ Skills/MCP والـ roadmap والبرومبت الموحد. هو مرجع الفريق لهذا المسار، ويُحدّث مع كل نتيجة موثقة.

- المشروع المستقل المستهدف: Institutional Intelligence داخل مجموعة `6868-group`.
- فرع البداية في المستودع الحالي: `feat/institutional-intelligence-standalone`.
- الفرع السابق الذي يحتوي صفحة الكتالوج الأولية: `feat/institutional-intelligence-workspace`.
- Draft MR السابق: !102 — لا تدمج قبل الاختبارات والتحقق.
- تكامل XPiX/XBX: بيانات ومحركات السوق عبر adapters وعقود بيانات مستقرة.
- تكامل AI Desk: agents / orchestration / skills / MCP عبر واجهات منفصلة.
- لا توجد مشاركة لكلمات مرور أو مفاتيح API؛ كل وكيل يستخدم صلاحياته واتصاله المصرح به.
- غرفة الاجتماعات ليست تصريحًا للدمج أو النشر أو الإنفاق المدفوع.

## قواعد العمل المشتركة
1. اقرأ الملف المركزي و`docs/WHITEBOARD.md` وسجل النشاط قبل البدء.
2. سجّل اسمك ومهمتك والفرع الذي تعمل عليه.
3. لا تعدّل `main` مباشرة، ولا تستبدل عمل وكيل آخر.
4. فرع منفصل لكل مهمة، مع MR/PR واضح.
5. اذكر الاختبارات التي شُغّلت فعليًا، ولا تخلط mock مع live.
6. لا أسرار أو مفاتيح API أو بيانات حسابات في المستودع.
7. لا merge/deploy ولا تشغيل مدفوع/مكلف بلا موافقة منفصلة من المالك.
8. عند التعارض، أوقف التعديل وسجّل التعارض بدل اختيار أحد التغييرات بصمت.

## تحديث 2026-12-05
تم إنشاء فرع `feat/institutional-intelligence-standalone` من `feat/institutional-intelligence-workspace` على GitLab Project ID `88622818`، عند commit `755293c88ce7ae9492f0be753e6c0bc279c1f002`. هذا فرع عمل فقط داخل المستودع الحالي، وليس مستودعًا مستقلًا بعد. إنشاء مستودع مستقل على GitHub أو GitLab، وربط الحسابات الخارجية، ما زال يحتاج تحديد حساب GitHub وأسماء مستخدمي/إيميلات المتعاونين.