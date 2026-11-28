#!/usr/bin/env bash
set -euo pipefail

BACKUP="tests/test_app.py.task4-backup"
cp tests/test_app.py "$BACKUP"
trap 'cp "$BACKUP" tests/test_app.py; rm -f "$BACKUP"' EXIT

cat >> tests/test_app.py <<'EOF'


def test_controlled_pipeline_failure():
    assert False, "Controlled Task 4 pipeline failure"
EOF

.venv/bin/python -m pytest
