from src.file_reader import read_logs

MAX_RESULTS = 100


def search_logs(file_path: str, keyword: str = "", start_line: int = 1) -> dict:
    """Returns the original log lines that contain the keyword (all lines if empty)."""
    matches = [
        {"line": number, "text": text}
        for number, text in enumerate(read_logs(file_path), start=1)
        if number >= start_line and text and keyword.lower() in text.lower()
    ]
    return {
        "total_matches": len(matches),
        "matches": matches[:MAX_RESULTS],
        "truncated": len(matches) > MAX_RESULTS,
    }
