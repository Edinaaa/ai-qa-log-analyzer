from src.file_reader import read_logs
from src.log_analyzer import analyze_logs
def analyze_log_file(file_path: str) -> dict:
    logs = read_logs(file_path)
    return analyze_logs(logs)
