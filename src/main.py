from src.analyze_log_file import analyze_log_file
from src.api_client import get_post
from dotenv import load_dotenv
from src.llm_client import explain_log_summary

import requests
import anthropic



if __name__ == "__main__":
    try:
        result = analyze_log_file("data/application.log")
        print(result)
        post = get_post()
        print(post)

        load_dotenv() 
        explanation = explain_log_summary(summary)

        print("\nAI QA Analysis:")
        print(explanation)
        """client = anthropic.Anthropic()
        message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=1024,
            messages=[{"role": "user", "content": "Hello, Claude"}],
        )
        print(message.content[0].text)"""
    except requests.exceptions.RequestException as e:
        print(f"An error occurred while making the API request: {e}")
    except FileNotFoundError:
        print("The specified log file was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")
