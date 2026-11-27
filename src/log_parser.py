
from datetime import datetime

def parse_log_line(log: str) -> dict | None:
    split_log = log.split()
    if len(split_log) == 0:
        return None
    elif len(split_log) < 4:
        return {"invalid": True, "raw": log}
    try:
        datetime.strptime(f"{split_log[0]} {split_log[1]}", "%Y-%m-%d %H:%M:%S")   
    except ValueError:
        return {"invalid": True, "raw": log}
    return {
        "date": split_log[0],
        "time": split_log[1],
        "level": split_log[2].lower(),
        "message": " ".join(split_log[3:]),
    }