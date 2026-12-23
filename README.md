# AI QA Log Analyzer

Give it a log file, and it looks for what went wrong and the most likely reason.

Python does the exact work (reading, parsing, counting and searching). Claude, an AI model, decides what to look at and explains what it found.

## How It Works

1. You run the program with a path to a log file.
2. Claude calls `analyze_log_file` to get an overview: lines per level, plus all warnings and errors with their timestamps.
3. Claude can call `search_logs` to look at the original lines, including INFO lines, where the cause is often hidden.
4. Claude explains what went wrong, keeping facts from the log separate from hypotheses.

## Supported Log Formats

| Format | Example |
|---|---|
| Text | `2026-11-22 08:17:01 ERROR Database connection failed` |
| JSON (one object per line, with `ts`, `level` and `msg`) | `{"ts":"2026-12-22T02:00:01Z","level":"error","msg":"job failed"}` |
| Web server access log | `192.0.2.10 - - [22/Dec/2026:14:00:03 +0000] "GET / HTTP/1.1" 200 5124` |

Access logs have no level, so it comes from the HTTP status: 500 and above is an error, 400-499 is a warning. Lines in other formats are reported as invalid.

## Installation

```bash
git clone https://github.com/Edinaaa/ai-qa-log-analyzer.git
cd ai-qa-log-analyzer
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

Create a file named `.env` in the project folder with your Anthropic API key. Git ignores this file, so the key is not committed.

```text
ANTHROPIC_API_KEY=your-key-here
```

## Usage

Run it from the project folder:

```bash
python -m src.main data/app_server.log
```

The `data` folder has sample logs to try. Each run uses the Claude API, which costs a small amount.

## Limitations

- **Privacy:** log content is sent to the Claude API. Remove passwords and personal data first.
- **Accuracy:** the answer is written by AI and can be wrong. Check it against the log.
- **Misleading log text:** a log can contain text that tries to give the AI instructions. The agent is told to ignore it, but this is not a guarantee.
- **Large files:** all warnings, errors and invalid lines are sent to Claude, so a large log with many of them costs more.

## Running Tests

```bash
python -m pytest
```

The tests use a fake Claude, so they need no API key and cost nothing.

## Project Structure

```text
data/                     sample logs
src/
  main.py                 command line: reads the file path, prints the answer
  agent.py                conversation with Claude and its tools
  analyze_log_file.py     tool 1: overview of a log file
  search_logs.py          tool 2: search the original lines
  log_analyzer.py         counts levels, collects important events
  log_parser.py           recognizes the log formats
  file_reader.py          reads the file
tests/                    tests for the code in src
```
