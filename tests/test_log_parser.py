from src.log_parser import parse_log_line
import pytest


def test_parse_log_line():
    result = parse_log_line(
        "2026-11-22 08:17:01 ERROR Database connection failed"
    )

    assert result["level"] == "error"
    assert result["message"] == "Database connection failed"

def test_parse_log_line_invalid():
    result = parse_log_line("Invalid log line")

    assert result["invalid"] is True
    assert result["raw"] == "Invalid log line"

def test_parse_log_line_empty():
    result = parse_log_line("")

    assert result is None

@pytest.mark.parametrize("level", ["INFO", "WARNING", "ERROR", "DEBUG"])
def test_parse_log_levels(level):
    log = f"2026-11-22 08:17:01 {level} Test message"

    result = parse_log_line(log)

    assert result["level"] == level.lower()

@pytest.mark.parametrize("level", ["CRITICAL", "TRACE"])
def test_parse_log_levels_unknown_levels(level):
    log = f"2026-11-22 08:17:01 {level} Test message"

    result = parse_log_line(log)

    assert "invalid" not in result
    assert result["level"] == level.lower()
    assert result["message"] == "Test message"

@pytest.mark.parametrize("invalid_log", ["2026-15-40 08:17:01 ERROR Invalid date",
                                    "2026-11-27 25:70:90 ERROR Invalid time",
                                    "banana apple ERROR Invalid date and time"])
def test_parse_log_line_invalid_datetime(invalid_log):
    result = parse_log_line(invalid_log)

    assert result["invalid"] is True
    assert result["raw"] == invalid_log 

