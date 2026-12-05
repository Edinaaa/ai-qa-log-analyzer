
import json
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()


def get_client():
    return Anthropic()


def explain_log_summary(summary: dict) -> str:
    client = get_client()

    summary_text = json.dumps(summary, indent=2)

    system_prompt = """
    You are an experienced QA assistant.

    Your task is to analyze application log summaries and help QA
    engineers investigate potential issues.

    Follow these rules:
    1. Identify important errors and warnings.
    2. Explain possible causes of the observed problems.
    3. Recommend what QA engineers and developers should investigate.
    4. Clearly separate facts directly supported by the logs
       from hypotheses or possible explanations.
    5. Never present an assumption as a confirmed fact.
    6. If the available information is insufficient, say so.
    """

    response = client.messages.create(
        model="claude-sonnet-5-5",
        max_tokens=1000,
        system=system_prompt,
        messages=[
            {
                "role": "user",
                "content": (
                    "Analyze this log summary and provide a QA report:\n"
                    f"{summary_text}"
                )
            }
        ]
    )

    return response.content[0].text
