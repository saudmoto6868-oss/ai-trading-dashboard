"""SSRF guard for the Prop Firms rules fetch: only public http(s) URLs may be fetched."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.prop_firms import _is_public_http_url as ok

for bad in ["file:///etc/passwd", "http://localhost:8080", "http://127.0.0.1/", "http://169.254.169.254/latest", "http://10.0.0.5/", "ftp://example.com", ""]:
    assert not ok(bad), bad
assert ok("https://1.1.1.1/")
print("test_prop_firms_ssrf OK")
