from src.analyze_log_file import  analyze_log_file
import pytest


def test_analyze_log_file():
    result = analyze_log_file("data/application.log")

    assert isinstance(result, dict)
    assert "summary" in result
    assert "invalid_lines" in result
    assert "errors" in result
    assert result["summary"]["info"] == 4
    assert result["summary"]["error"] == 2
    assert result["summary"]["warning"] == 2
    assert result["summary"]["debug"] == 1

    assert result["errors"] == [
        "Database connection failed",
        "API request failed"
    ]
def test_analyze_log_file_not_found():
    with pytest.raises(FileNotFoundError):
        analyze_log_file("nonexistent.log")

