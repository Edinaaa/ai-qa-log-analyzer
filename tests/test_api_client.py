
import requests
import pytest

from unittest.mock import patch
from src.api_client import get_post


def test_get_post_success():
    with patch("src.api_client.requests.get") as mock_get:
        mock_get.return_value.json.return_value = {
            "userId": 1,
            "id": 1,
            "title": "Test title",
            "body": "Test body"
        }

        result = get_post()

        assert isinstance(result, dict)
        assert result["title"] == "Test title"

        mock_get.assert_called_once_with(
            "https://jsonplaceholder.typicode.com/posts/1",
            timeout=10
        )



def test_get_post_timeout():
    with patch("src.api_client.requests.get") as mock_get:
        mock_get.side_effect = requests.exceptions.Timeout

        with pytest.raises(requests.exceptions.Timeout):
            get_post()

def test_get_post_connection_error():
    with patch("src.api_client.requests.get") as mock_get:
        mock_get.side_effect = requests.exceptions.ConnectionError

        with pytest.raises(requests.exceptions.ConnectionError):
            get_post()
            
def test_get_post_http_error():
    with patch("src.api_client.requests.get") as mock_get:
        mock_get.return_value.raise_for_status.side_effect = (
            requests.exceptions.HTTPError("500 Server Error")
        )

        with pytest.raises(requests.exceptions.HTTPError):
            get_post()