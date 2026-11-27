from src.log_parser import parse_log_line

def analyze_logs(logs: list[str]) -> dict:
    log_summary = {}
    error_messages = []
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

        if  level  == "error":
            error_messages.append(parsed_log.get("message"))
    return {
        "summary": log_summary,
        "invalid_lines": invalid_lines,
        "errors": error_messages
    }