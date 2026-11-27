from analyze_log_file import analyze_log_file



def validate_error_count(value: str) -> int:
    try:
       return  int(value)
    except ValueError:
        return -1
       



if __name__ == "__main__":
    result = analyze_log_file("data/application.log")
    print(result)

