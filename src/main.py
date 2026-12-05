from src.analyze_log_file import analyze_log_file
from src.api_client import get_zahtjev


def validate_error_count(value: str) -> int:
    try:
       return  int(value)
    except ValueError:
        return -1
       



if __name__ == "__main__":
    result = analyze_log_file("data/application.log")
    print(result)
    zahtjev = get_zahtjev()
    print(zahtjev)
