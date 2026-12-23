from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from src.agent import run_agent, run_tool


def text_block(text):
    return SimpleNamespace(type="text", text=text)


def tool_use_block(tool_id, name, tool_input):
    return SimpleNamespace(type="tool_use", id=tool_id, name=name, input=tool_input)


def fake_response(stop_reason, content):
    return SimpleNamespace(stop_reason=stop_reason, content=content)

def test_agent_calls_tool_then_answers():
    client = MagicMock()
    client.messages.create.side_effect = [
        fake_response(
            "tool_use",
            [tool_use_block("tool_1", "analyze_log_file",
                            {"file_path": "data/application.log"})],
        ),
        fake_response("end_turn", [text_block("Database failure is the likely cause.")]),
    ]

    result = run_agent("Analyze data/application.log", client)

    assert result == "Database failure is the likely cause."
    assert client.messages.create.call_count == 2

    messages = client.messages.create.call_args.kwargs["messages"]
    tool_result = messages[2]["content"][0]
    assert tool_result["tool_use_id"] == "tool_1"
    assert tool_result["is_error"] is False
    assert "Database connection failed" in tool_result["content"]


def test_agent_answers_without_tool():
    client = MagicMock()
    client.messages.create.return_value = fake_response(
        "end_turn", [text_block("Hello!")]
    )

    assert run_agent("Hi", client) == "Hello!"
    assert client.messages.create.call_count == 1


def test_agent_warns_when_answer_is_cut_off():
    client = MagicMock()
    client.messages.create.return_value = fake_response(
        "max_tokens", [text_block("The likely cause is")]
    )

    result = run_agent("Hi", client)

    assert result.startswith("The likely cause is")
    assert "cut off" in result


def test_agent_stops_after_max_steps():
    client = MagicMock()
    client.messages.create.return_value = fake_response(
        "tool_use",
        [tool_use_block("tool_x", "analyze_log_file",
                        {"file_path": "data/application.log"})],
    )

    with pytest.raises(RuntimeError):
        run_agent("Loop forever", client)


def test_run_tool_file_not_found():
    output, is_error = run_tool("analyze_log_file", {"file_path": "missing.log"})

    assert is_error is True
    assert "missing.log" in output


def test_run_tool_unknown_tool():
    output, is_error = run_tool("no_such_tool", {})

    assert is_error is True
    assert "no_such_tool" in output


def test_run_tool_missing_argument():
    output, is_error = run_tool("analyze_log_file", {})

    assert is_error is True
    assert "TypeError" in output


def test_run_tool_path_is_a_folder(tmp_path):
    _, is_error = run_tool("analyze_log_file", {"file_path": str(tmp_path)})

    assert is_error is True


def test_run_tool_file_is_not_utf8(tmp_path):
    log_file = tmp_path / "utf16.log"
    log_file.write_text("2026-11-22 08:17:01 ERROR Failed", encoding="utf-16")

    output, is_error = run_tool("analyze_log_file", {"file_path": str(log_file)})

    assert is_error is True
    assert "UnicodeDecodeError" in output


def test_agent_continues_after_tool_error():
    client = MagicMock()
    client.messages.create.side_effect = [
        fake_response("tool_use", [tool_use_block("tool_1", "analyze_log_file", {})]),
        fake_response("end_turn", [text_block("I could not read the log.")]),
    ]

    assert run_agent("Analyze the log", client) == "I could not read the log."

    messages = client.messages.create.call_args.kwargs["messages"]
    assert messages[2]["content"][0]["is_error"] is True


