import json
from pathlib import Path

REPORT_PATH = Path("/app/report.json")


def test_report_exists():
    """1. The report file exists at `/app/report.json`."""
    assert REPORT_PATH.exists(), "report.json was not created"


def test_report_is_valid_json():
    """2. The report file is valid JSON containing a single dictionary object."""
    with REPORT_PATH.open() as f:
        data = json.load(f)

    assert isinstance(data, dict), "report.json must contain a JSON object"


def test_total_requests():
    """3. The `total_requests` key has the correct count of total requests."""
    with REPORT_PATH.open() as f:
        data = json.load(f)

    assert data.get("total_requests") == 6, "total_requests value is incorrect"


def test_unique_ips():
    """4. The `unique_ips` key has the correct count of unique client IP addresses."""
    with REPORT_PATH.open() as f:
        data = json.load(f)

    assert data.get("unique_ips") == 3, "unique_ips value is incorrect"


def test_top_path():
    """5. The `top_path` key has the correct most popular path string."""
    with REPORT_PATH.open() as f:
        data = json.load(f)

    assert data.get("top_path") == "/index.html", "top_path value is incorrect"
