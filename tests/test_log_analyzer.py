from src.log_analyzer import  analyze_logs
import pytest

@pytest.fixture
def sample_logs():
    return [
        "2026-11-22 08:15:10 INFO Application started",
        "2026-11-22 08:17:01 ERROR Database connection failed",
        "2026-11-22 08:18:30 WARNING High memory usage"
    ]

def test_analyze_logs_with_fixture(sample_logs):
    result = analyze_logs(sample_logs)

    assert result["summary"]["info"] == 1
    assert result["summary"]["error"] == 1
    assert result["summary"]["warning"] == 1

def test_analyze_logs(sample_logs):
    result = analyze_logs(sample_logs)

    assert result["summary"]["info"] == 1
    assert result["summary"]["error"] == 1
    assert result["summary"]["warning"] == 1
    assert len(result["important_events"]) == 2

def test_analyze_logs_with_invalid_lines():
    logs = [
        "2026-11-22 08:15:10 INFO Application started",
        "Invalid log line",
        "2026-11-22 08:17:01 ERROR Database connection failed"
    ]

    result = analyze_logs(logs)

    assert len(result["invalid_lines"]) == 1
    assert result["invalid_lines"][0] == "Invalid log line"
    assert result["summary"]["info"] == 1
    assert result["summary"]["error"] == 1

def test_analyze_logs_empty():
    result = analyze_logs([])

    assert result == {
        "summary": {},
        "invalid_lines": [],
        "important_events": []
    }

@pytest.mark.parametrize("level", ["WARNING", "WARN", "ERROR", "CRITICAL", "FATAL"])
def test_important_levels_are_kept_with_timestamp(level):
    result = analyze_logs([f"2026-11-22 08:17:01 {level} Something happened"])

    assert result["important_events"] == [{
        "timestamp": "2026-11-22 08:17:01",
        "level": level.lower(),
        "message": "Something happened",
    }]

@pytest.mark.parametrize("level", ["INFO", "DEBUG"])
def test_routine_levels_are_only_counted(level):
    result = analyze_logs([f"2026-11-22 08:17:01 {level} Something happened"])

    assert result["summary"] == {level.lower(): 1}
    assert result["important_events"] == []


