import argparse
import os
import sys

import anthropic
from dotenv import load_dotenv

from src.agent import run_agent


def main(argv=None) -> int:
    """Analyzes the given log file. Returns 0 for success, 1 for failure."""
    parser = argparse.ArgumentParser(description="Find out what went wrong in a log file.")
    parser.add_argument("file_path", help="path to the log file")
    file_path = parser.parse_args(argv).file_path

    if not os.path.isfile(file_path):
        print(f"Log file not found: {file_path}")
        return 1

    load_dotenv()
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("ANTHROPIC_API_KEY is missing. Add it to your .env file.")
        return 1

    try:
        answer = run_agent(
            f"Analyze the log file {file_path} and explain what went wrong "
            "and the most likely reason.",
            anthropic.Anthropic(),
        )
    except (anthropic.AnthropicError, RuntimeError) as e:
        print(f"The analysis failed: {e}")
        return 1

    print(answer)
    return 0


if __name__ == "__main__":
    sys.exit(main())
