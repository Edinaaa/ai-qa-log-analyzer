# AI QA Log Analyzer

An AI-powered QA assistant designed to analyze application logs, investigate test failures, identify potential root causes, and generate structured reports.

## Project Vision

The goal of this project is to build an AI agent that helps QA engineers investigate failed tests and application issues without manually reviewing thousands of log lines.

The agent will combine deterministic Python-based log analysis with LLM reasoning and external tools to investigate failures, check service availability, and generate actionable QA reports.

## Current Features

- Read application logs from files.
- Parse log entries and extract timestamps, log levels, and messages.
- Count occurrences of different log levels.
- Identify and collect error messages.
- Detect invalid log entries.
- Perform HTTP GET requests using Python Requests.
- Configure request timeouts and handle HTTP errors.
- Automated testing with Pytest.
- Mock external API requests during testing.

## Planned Features

### AI Analysis
- Integrate an LLM to analyze extracted log information.
- Identify relationships between warnings and errors.
- Suggest possible root causes and troubleshooting steps.
- Distinguish confirmed facts from AI-generated hypotheses.

### AI Agent and Tools
- Implement an agent capable of deciding which tools to use.
- Use the existing log analyzer as an agent tool.
- Check service availability through HTTP health checks.
- Retrieve Git commit information.
- Integrate with Jira to generate bug reports.

### Reporting
- Generate structured JSON reports.
- Include probable root causes and supporting evidence.
- Provide QA and developer recommendations.
- Generate suggested bug reports with titles, reproduction steps, expected results, and actual results.

### Automation and Scalability
- Provide a command-line interface (CLI).
- Support automated execution through GitHub Actions.
- Process large log files efficiently.
- Reduce log data into relevant summaries before sending it to an LLM.

## Tech Stack

- Python
- Requests
- Pytest
- unittest.mock
- LLM API (planned)
- Git and GitHub
- GitHub Actions (planned)

## Project Structure

```text
ai-qa-log-analyzer/
│
├── data/
│   └── application.log
│
├── src/
│   ├── main.py
│   ├── file_reader.py
│   ├── log_parser.py
│   ├── log_analyzer.py
│   ├── analyze_log_file.py
│   └── api_client.py
│
├── tests/
│   ├── test_analyze_log_file.py
│   ├── test_log_analyzer.py
│   ├── test_log_parser.py
│   ├── test_read_logs.py
│   └── test_api_client.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/Edinaaa/ai-qa-log-analyzer.git
cd ai-qa-log-analyzer
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project root:

```bash
python -m src.main
```

The current version analyzes the configured application log file and displays the results.

## Running Tests

Run all tests:

```bash
python -m pytest -v
```

The test suite covers log parsing, log analysis, API requests, and error handling.

External API requests are mocked during testing to avoid dependency on network availability.

## Long-Term Goal

The final application will support commands similar to:

```bash
python -m loganalyzer data/application.log "Why did the test fail?"
```

The agent will analyze the logs, use relevant tools to investigate potential issues, and generate a structured QA report.