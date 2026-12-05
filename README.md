# Institutional Intelligence

مشروع مستقل تحت مجموعة 6868. قواعد العمل في [RULES.md](RULES.md).

## التشغيل
```bash
python3 -m unittest discover -s tests
```

## الهيكل
- `core/` عقد Evidence، حارس lookahead، سجل المحركات (lazy)، مهام الخلفية.
- `engines/` محركات تحليل (كل محرك ملف واحد، دالة واحدة، تستقبل `as_of`).
- `adapters/` قراءة كود الداشبورد بالمسار، بدون نسخ. يحتاج `II_DASHBOARD_PATH`.
- `tests/` اختبارات stdlib.
