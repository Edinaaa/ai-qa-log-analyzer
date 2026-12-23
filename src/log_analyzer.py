from src.log_parser import parse_log_line

# Levels that matter when investigating a problem.
IMPORTANT_LEVELS = {"warning", "warn", "error", "critical", "fatal"}

def analyze_logs(logs: list[str]) -> dict:
    log_summary = {}
    important_events = []
    invalid_lines = []
    for log in logs:
        parsed_log = parse_log_line(log)
        if parsed_log is None:
            continue
        if parsed_log.get("invalid"):
            invalid_lines.append(parsed_log.get("raw"))
            continue
        
        level = parsed_log["level"]
        log_summary.setdefault(level, 0)
        log_summary[level] += 1

        if level in IMPORTANT_LEVELS:
            important_events.append({
                "timestamp": f"{parsed_log['date']} {parsed_log['time']}",
                "level": level,
                "message": parsed_log["message"],
            })
    return {
        "summary": log_summary,
        "invalid_lines": invalid_lines,
        "important_events": important_events
    }