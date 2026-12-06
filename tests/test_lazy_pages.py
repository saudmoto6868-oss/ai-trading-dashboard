"""main.py loads page modules only when a page opens (light-and-lazy 2026-12-06). A wrong module / function name would
only fail when that page is clicked, so resolve every _lazy_page(...) target here. No Streamlit run. Plain script."""
import importlib, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
src = open(os.path.join(ROOT, "main.py"), encoding="utf-8").read()
targets = re.findall(r'_lazy_page\("([\w.]+)", "(\w+)"\)', src)
assert len(targets) >= 11, targets
for mod, fn in targets:
    assert callable(getattr(importlib.import_module(mod), fn)), (mod, fn)
assert callable(importlib.import_module("modules.page_lab")._source_ping)
for line in src.splitlines():   # no page module is imported at the top of main.py any more
    assert not re.match(r"from modules(\.page_(playbook|academy|options|alerts|journal|hub|radar|workspace|lab|ai)\b| import page_)", line), line
print("ok lazy pages:", len(targets), "targets")
