import json
from pathlib import Path


REPORT_PATH = Path("/app/report.json")


def load_report():
    assert REPORT_PATH.exists(), "report.json was not created"

    try:
        with REPORT_PATH.open("r", encoding="utf-8") as file:
            return json.load(file)
    except json.JSONDecodeError as error:
        raise AssertionError("report.json does not contain valid JSON") from error


def test_report_has_expected_structure():
    report = load_report()

    assert isinstance(report, dict), "report must be a JSON object"
    assert set(report.keys()) == {
        "total_requests",
        "unique_ips",
        "top_path",
    }, "report contains incorrect or missing keys"


def test_total_requests():
    report = load_report()

    assert isinstance(report["total_requests"], int)
    assert report["total_requests"] == 6


def test_unique_ips():
    report = load_report()

    assert isinstance(report["unique_ips"], int)
    assert report["unique_ips"] == 3


def test_top_path():
    report = load_report()

    assert isinstance(report["top_path"], str)