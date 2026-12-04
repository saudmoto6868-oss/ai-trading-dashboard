#!/usr/bin/env bash
# Shared, deterministic hard-gate checks for hosted CI providers.
# Keep this list aligned with the blocking gates in .gitlab-ci.yml.
set -euo pipefail

command -v python3 >/dev/null 2>&1 || { echo "python3 is required" >&2; exit 2; }
command -v node >/dev/null 2>&1 || { echo "node is required" >&2; exit 2; }

# Use an isolated environment so Ubuntu's externally-managed Python is not modified.
python3 -m venv .ci-venv
source .ci-venv/bin/activate
python -m pip install --quiet --upgrade pip
python -m pip install --quiet numpy tzdata

tests=(
  tests/test_v7_struct.py
  tests/test_v7_live_wiring.py
  tests/test_v7_extra.py
  tests/test_v7_smc.py
  tests/test_v7_ind2.py
  tests/test_desk_risk.py
  tests/test_horizons_sizing.py
  tests/test_desk_js.py
  tests/test_workspace_parts_sync.py
  tests/test_streamlit_iframe_migration.py
)

for test_file in "${tests[@]}"; do
  echo "===== ${test_file} ====="
  PYTHONPATH=. python "${test_file}"
done

echo "Hosted hard-gate suite completed successfully."
