"""Verifier for dynamo/log-report.

Each test maps 1:1 to a numbered success criterion in instruction.md.
Expected values are derived from environment/access.log, which contains
6 non-empty lines, 3 distinct client IPs (192.168.0.1, 192.168.0.2,
10.0.0.5), and /index.html as the most requested path (3 hits).
"""

import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_report_is_valid_json_object():
    # Criterion 1: /app/report.json exists and parses as a JSON object.
    assert REPORT.exists(), "no /app/report.json found"
    data = _load()
    assert isinstance(data, dict), "report.json is not a JSON object"


def test_total_requests():
    # Criterion 2: "total_requests" equals the number of non-empty log lines.
    data = _load()
    assert data.get("total_requests") == 6, (
        f"total_requests should be 6, got {data.get('total_requests')!r}"
    )


def test_unique_ips():
    # Criterion 3: "unique_ips" equals the number of distinct client IPs.
    data = _load()
    assert data.get("unique_ips") == 3, (
        f"unique_ips should be 3, got {data.get('unique_ips')!r}"
    )


def test_top_path():
    # Criterion 4: "top_path" equals the most frequently requested path.
    data = _load()
    assert data.get("top_path") == "/index.html", (
        f"top_path should be '/index.html', got {data.get('top_path')!r}"
    )
