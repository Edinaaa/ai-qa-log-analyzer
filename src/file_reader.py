

def read_logs(file_path: str) -> list[str]:
    with open(file_path, "r", encoding="utf-8") as file:
        logs = [line.strip() for line in file.readlines()]
    return logs
