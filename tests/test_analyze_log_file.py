from src.analyze_log_file import  analyze_log_file
import pytest


def test_analyze_log_file():
    result = analyze_log_file("data/application.log")

    assert isinstance(result, dict)
    assert "summary" in result
    assert "invalid_lines" in result
    assert "important_events" in result
    assert result["summary"]["info"] == 4
    assert result["summary"]["error"] == 2
    assert result["summary"]["warning"] == 2
    assert result["summary"]["debug"] == 1

    assert result["important_events"] == [
        {"timestamp": "2026-11-22 08:16:30", "level": "warning",
         "message": "Slow database response"},
        {"timestamp": "2026-11-22 08:17:01", "level": "error",
         "message": "Database connection failed"},
        {"timestamp": "2026-11-22 08:17:20", "level": "error",
         "message": "API request failed"},
        {"timestamp": "2026-11-22 08:18:30", "level": "warning",
         "message": "High memory usage"},
    ]

def test_analyze_log_file_not_found():
    with pytest.raises(FileNotFoundError):
        analyze_log_file("nonexistent.log")

