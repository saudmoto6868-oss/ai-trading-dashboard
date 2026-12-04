"""Plain script: render.yaml runs the same app as Streamlit Cloud, deploys only by hand, and holds no secrets. (Plain text checks: CI has no PyYAML.)"""
import re
from pathlib import Path

txt = (Path(__file__).resolve().parent.parent / "render.yaml").read_text()
val = lambda k: re.search(rf"^\s*{k}:\s*(.+?)\s*$", txt, re.M).group(1)
assert "streamlit run main.py" in val("startCommand") and "$PORT" in val("startCommand")
assert val("buildCommand") == "pip install -r requirements.txt"
assert val("healthCheckPath") == "/_stcore/health"
assert val("autoDeploy") == "false", "deploys stay manual (owner decision)"
keys = re.findall(r"^\s*- key:\s*(\S+)", txt, re.M)
assert keys and not any(w in k for k in keys for w in ("KEY", "TOKEN", "SECRET", "PASSWORD", "APP_USERS")), keys
assert "sync: false" not in txt and "generateValue" not in txt
print("ok render blueprint")
