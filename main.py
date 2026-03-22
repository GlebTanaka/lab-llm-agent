"""
main.py — The agent loop.

This is the top-level entry point. It wires together all the pieces:
  - context.py  → build the system prompt
  - tools.py    → tool definitions (TOOLS) and execution (run_tool)
  - llm.py      → send messages to the LLM

The loop:
  1. Send user message + TOOLS to the LLM
  2. If LLM replies with text → print it and stop
  3. If LLM wants a tool → run it, append results, go back to step 1
"""

from context import build_system_prompt
from tools import TOOLS, run_tool
from llm import chat


def run_agent(user_input: str):
    system = build_system_prompt()
    messages = [{"role": "user", "content": user_input}]

    while True:
        response = chat(messages, system=system, tools=TOOLS)

        if response.stop_reason == "end_turn":
            # LLM is done — find the text block and print it
            for block in response.content:
                if block.type == "text":
                    print(block.text)
            break

        if response.stop_reason == "tool_use":
            # 1. Append the assistant's response (with tool_use blocks) to history
            messages.append({"role": "assistant", "content": response.content})

            # 2. Run each tool the LLM asked for
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    print(f"[tool] {block.name}({block.input})")
                    result = run_tool(block.name, block.input)
                    tool_results.append({
                        "type": "tool_result",
                        "tool_use_id": block.id,
                        "content": result,
                    })

            # 3. Send the tool results back as a user turn
            messages.append({"role": "user", "content": tool_results})

            # Loop continues — LLM will now respond with the next step


if __name__ == "__main__":
    print("Coding agent ready. Ask something about this repo.\n")
    user_input = input("You: ")
    print()
    run_agent(user_input)
