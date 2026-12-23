import pytest

from src.analyze_log_file import analyze_log_file
from src.log_parser import parse_log_line


@pytest.mark.parametrize("file_path, summary", [
    ("data/email_worker.log", {"info": 8, "warn": 1, "error": 1}),
    ("data/access.log", {"info": 5, "warning": 5}),
    ("data/app_server.log", {"info": 9, "warn": 1}),
])
def test_every_line_of_each_format_is_parsed(file_path, summary):
    result = analyze_log_file(file_path)

    assert result["invalid_lines"] == []
    assert result["summary"] == summary


def test_json_line_keeps_extra_fields():
    result = parse_log_line(
        '{"ts":"2026-12-22T02:00:01.950Z","level":"error","msg":"job failed","error":"Bad address"}'
    )

    assert result == {"date": "2026-12-22", "time": "02:00:01.950Z",
                      "level": "error", "message": "job failed error=Bad address"}


@pytest.mark.parametrize("status, level", [(200, "info"), (302, "info"),
                                           (404, "warning"), (500, "error")])
def test_access_log_level_comes_from_status(status, level):
    result = parse_log_line(
        f'192.0.2.1 - - [22/Dec/2026:14:00:03 +0000] "GET /x HTTP/1.1" {status} 10 "-" "curl"'
    )

    assert result == {"date": "2026-12-22", "time": "14:00:03+0000", "level": level,
                      "message": f"GET /x HTTP/1.1 -> {status} (from 192.0.2.1)"}


@pytest.mark.parametrize("line", [
    '{"ts": broken',
    '{"level":"info","msg":"no timestamp"}',
    '{"ts":"yesterday","level":"info","msg":"bad timestamp"}',
    '192.0.2.1 - - [99/Dec/2026:14:00:03 +0000] "GET / HTTP/1.1" 200 10',
])
def test_broken_lines_are_invalid(line):
    assert parse_log_line(line) == {"invalid": True, "raw": line}
