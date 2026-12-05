import json
import os
import sys
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..")
sys.path.insert(0, ROOT)

STATUS = {"adopt-candidate", "needs-check", "reference-only", "rejected", "exists"}
LICENSE = {"verified", "secondary", "unverified"}


def _load(name):
    with open(os.path.join(ROOT, "catalog", name), encoding="utf-8") as f:
        return json.load(f)


class CatalogTests(unittest.TestCase):
    def test_tools_schema(self):
        for e in _load("tools.json")["entries"]:
            for key in ("name", "license", "license_status", "status", "risk"):
                self.assertIn(key, e, e.get("name"))
            self.assertIn(e["license_status"], LICENSE, e["name"])
            self.assertIn(e["status"], STATUS, e["name"])

    def test_unverified_never_adopted(self):
        for e in _load("tools.json")["entries"]:
            if e["license_status"] == "unverified":
                self.assertNotEqual(e["status"], "adopt-candidate", e["name"])

    def test_reuse_map_paths_are_listed_and_unique(self):
        entries = _load("reuse_map.json")["entries"]
        keys = [(e["project"], e["path"]) for e in entries]
        self.assertEqual(len(keys), len(set(keys)))
        for e in entries:
            self.assertEqual(e["status"], "exists")
            self.assertNotIn("..", e["path"])


if __name__ == "__main__":
    unittest.main()
