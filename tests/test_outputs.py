import json
from pathlib import Path

REPORT = Path("/app/report.json")


def _load():
    return json.loads(REPORT.read_text())


def test_total_requests():
    """Criterion: report contains the correct total number of requests (6)."""
    assert _load()["total_requests"] == 6, "total_requests must be 6"


def test_unique_ips():
    """Criterion: report contains the correct number of unique client IPs (3)."""
    assert _load()["unique_ips"] == 3, "unique_ips must be 3"


def test_top_path():
    """Criterion: report identifies the most-requested path (/index.html)."""
    assert _load()["top_path"] == "/index.html", "top_path must be /index.html"
