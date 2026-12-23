from unittest.mock import patch

import pytest

from src.main import main


@pytest.fixture
def mock_agent(monkeypatch):
    """Replaces the real agent and API key, so tests never call Claude."""
    monkeypatch.setenv("ANTHROPIC_API_KEY", "test-key")
    with patch("src.main.load_dotenv"), patch("src.main.run_agent") as mock:
        mock.return_value = "The database failed."
        yield mock


def test_main_analyzes_the_given_file(mock_agent, tmp_path, capsys):
    log_file = tmp_path / "my_app.log"
    log_file.write_text("2026-11-22 08:17:01 ERROR Failed", encoding="utf-8")

    assert main([str(log_file)]) == 0

    assert str(log_file) in mock_agent.call_args.args[0]
    assert "The database failed." in capsys.readouterr().out


def test_main_missing_file(mock_agent, capsys):
    assert main(["missing.log"]) == 1

    assert "missing.log" in capsys.readouterr().out
    mock_agent.assert_not_called()


def test_main_missing_api_key(mock_agent, monkeypatch, capsys):
    monkeypatch.delenv("ANTHROPIC_API_KEY")

    assert main(["data/application.log"]) == 1

    assert "ANTHROPIC_API_KEY" in capsys.readouterr().out
    mock_agent.assert_not_called()


def test_main_reports_agent_failure(mock_agent, capsys):
    mock_agent.side_effect = RuntimeError("Agent did not finish")

    assert main(["data/application.log"]) == 1

    assert "Agent did not finish" in capsys.readouterr().out
