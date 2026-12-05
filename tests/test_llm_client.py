
from unittest.mock import patch, MagicMock
from src.llm_client import explain_log_summary
import json


def test_explain_log_summary():
    summary = {
        "summary": {
            "info": 4,
            "warning": 2,
            "error": 2
        },
        "invalid_lines": [],
        "errors": [
            "Database connection failed",
            "API request failed"
        ]
    }

    mock_client = MagicMock()
    mock_client.messages.create.return_value.content = [
        MagicMock(text="Possible database connection issue.")
    ]

    with patch(
        "src.llm_client.get_client",
        return_value=mock_client
    ):
        result = explain_log_summary(summary)

    assert result == "Possible database connection issue."

    mock_client.messages.create.assert_called_once()

    call_args = mock_client.messages.create.call_args

    sent_message = call_args.kwargs["messages"][0]["content"]

    assert json.dumps(summary, indent=2) in sent_message
