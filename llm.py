"""
llm.py — Thin wrapper around the Anthropic API.

Single responsibility: send messages, return the response text.
All other logic (context building, tools) lives elsewhere.
"""

import os
import anthropic
from dotenv import load_dotenv
load_dotenv()


MODEL = "claude-sonnet-4-6"

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def chat(messages: list[dict], system: str = "") -> str:
    """
    Send a list of messages to the LLM and return the response text.

    Args:
        messages: conversation history in Anthropic format
                  [{"role": "user", "content": "..."}, ...]
        system:   optional system prompt

    Returns:
        The assistant's reply as a plain string.
    """
    response = client.messages.create(
        model=MODEL,
        max_tokens=4096,
        system=system,
        messages=messages,
    )
    return response.content[0].text


if __name__ == "__main__":
    # Quick smoke test — make sure the API key and connection work
    reply = chat(
        messages=[{"role": "user", "content": "Say hello in one sentence."}],
        system="You are a helpful assistant.",
    )
    print(reply)
