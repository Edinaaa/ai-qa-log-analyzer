from src.analyze_log_file import analyze_log_file
from src.api_client import get_requests



if __name__ == "__main__":
    result = analyze_log_file("data/application.log")
    print(result)
    requests = get_requests()
    print(requests)
