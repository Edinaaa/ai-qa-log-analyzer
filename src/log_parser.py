import json
import re
from datetime import datetime

# Web server access log, e.g.:
# 192.0.2.10 - - [22/Dec/2026:14:00:03 +0000] "GET / HTTP/1.1" 200 5124 ...
ACCESS_LOG_PATTERN = re.compile(
    r'^(?P<ip>\S+) \S+ \S+ \[(?P<time>[^\]]+)\] "(?P<request>[^"]*)" (?P<status>\d{3})\b'
)


def parse_log_line(log: str) -> dict | None:
    """Detects the format of a log line and extracts date, time, level and message."""
    log = log.strip()
    if not log:
        return None

    try:
        if log.startswith("{"):
            return parse_json_line(log)
        access_match = ACCESS_LOG_PATTERN.match(log)
        if access_match:
            return parse_access_line(access_match)
        return parse_text_line(log)
    except (ValueError, KeyError):
        return {"invalid": True, "raw": log}


def parse_text_line(log: str) -> dict:
    """2026-11-22 08:17:01 ERROR Database connection failed"""
    parts = log.split()
    if len(parts) < 4:
        raise ValueError("Too few parts")
    datetime.fromisoformat(f"{parts[0]} {parts[1]}")  # raises ValueError if invalid
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2].lower(),
        "message": " ".join(parts[3:]),
    }


def parse_json_line(log: str) -> dict:
    """{"ts": "2026-12-22T01:00:00Z", "level": "info", "msg": "started", ...}"""
    fields = json.loads(log)
    timestamp = str(fields.pop("ts"))
    datetime.fromisoformat(timestamp)
    date, _, time = timestamp.replace("T", " ").partition(" ")
    level = str(fields.pop("level")).lower()
    message = str(fields.pop("msg"))

    # Keep the other fields (error, jobId...), because they often hold the reason.
    details = " ".join(f"{key}={value}" for key, value in fields.items())
    return {
        "date": date,
        "time": time,
        "level": level,
        "message": f"{message} {details}".strip(),
    }


def parse_access_line(match: re.Match) -> dict:
    """Access logs have no level, so it is based on the HTTP status code."""
    timestamp = datetime.strptime(match["time"], "%d/%b/%Y:%H:%M:%S %z")
    status = int(match["status"])
    if status >= 500:
        level = "error"
    elif status >= 400:
        level = "warning"
    else:
        level = "info"
    return {
        "date": timestamp.strftime("%Y-%m-%d"),
        "time": timestamp.strftime("%H:%M:%S%z"),
        "level": level,
        "message": f"{match['request']} -> {status} (from {match['ip']})",
    }
