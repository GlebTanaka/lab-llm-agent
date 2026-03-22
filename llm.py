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


def chat(messages: list[dict], system: str = "", tools: list[dict] = []):
    """
    Send a list of messages to the LLM and return the raw response.

    Args:
        messages: conversation history in Anthropic format
                  [{"role": "user", "content": "..."}, ...]
        system:   optional system prompt
        tools:    optional list of tool definitions (Anthropic tool schema)

    Returns:
        The raw API response object. Check response.stop_reason to know
        whether the LLM replied with text ("end_turn") or wants to call
        a tool ("tool_use").
    """
    kwargs = dict(
        model=MODEL,
        max_tokens=4096,
        system=system,
        messages=messages,
    )
    if tools:
        kwargs["tools"] = tools

    return client.messages.create(**kwargs)


if __name__ == "__main__":
    # Quick smoke test — make sure the API key and connection work
    response = chat(
        messages=[{"role": "user", "content": "Say hello in one sentence."}],
        system="You are a helpful assistant.",
    )
    print(response.stop_reason)
    print(response.content[0].text)
