from src.file_reader import read_logs
import pytest

def test_read_logs_file_not_found():
    with pytest.raises(FileNotFoundError):
        read_logs("nonexistent.log")
        
def test_read_logs_existing_file():
    result = read_logs("data/application.log")

    assert isinstance(result, list)
    assert len(result) > 0
