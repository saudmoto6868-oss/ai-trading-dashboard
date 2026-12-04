"""Plain script: render.yaml runs the same app as Streamlit Cloud, deploys only by hand, and holds no secrets."""
from pathlib import Path
import yaml

root = Path(__file__).resolve().parent.parent
bp = yaml.safe_load((root / "render.yaml").read_text())
svc = bp["services"][0]
assert "streamlit run main.py" in svc["startCommand"] and "$PORT" in svc["startCommand"]
assert svc["buildCommand"] == "pip install -r requirements.txt"
assert svc["healthCheckPath"] == "/_stcore/health"
assert svc["autoDeploy"] is False, "deploys stay manual (owner decision)"
keys = {e["key"] for e in svc.get("envVars", [])}
assert not any(w in k for k in keys for w in ("KEY", "TOKEN", "SECRET", "PASSWORD", "APP_USERS")), keys
assert all("value" in e and "sync" not in e for e in svc["envVars"])
print("ok render blueprint")
