import json
import os
import pytest

REPORT_PATH = "/app/report.json"

def get_report():
    assert os.path.exists(REPORT_PATH), f"Report file does not exist at {REPORT_PATH}"
    with open(REPORT_PATH, "r") as f:
        return json.load(f)

def test_criterion_1_file_exists_and_valid_json():
    data = get_report()
    assert isinstance(data, dict), "Report must be a valid JSON object"

def test_criterion_2_total_requests():
    data = get_report()
    assert "total_requests" in data, "Missing 'total_requests' key"
    assert isinstance(data["total_requests"], int), "'total_requests' must be an integer"
    assert data["total_requests"] > 0, "'total_requests' should be greater than 0"

def test_criterion_3_status_codes():
    data = get_report()
    assert "status_codes" in data, "Missing 'status_codes' key"
    assert isinstance(data["status_codes"], dict), "'status_codes' must be a dictionary"
    for code, count in data["status_codes"].items():
        assert isinstance(code, str), "Status code key must be a string"
        assert isinstance(count, int), "Status code count must be an integer"

def test_criterion_4_top_endpoints():
    data = get_report()
    assert "top_endpoints" in data, "Missing 'top_endpoints' key"
    assert isinstance(data["top_endpoints"], list), "'top_endpoints' must be a list"
    assert len(data["top_endpoints"]) <= 3, "'top_endpoints' should contain at most 3 items"
    for ep in data["top_endpoints"]:
        assert isinstance(ep, str), "Endpoint entries must be strings"
