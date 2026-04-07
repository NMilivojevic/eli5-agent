"""
ELI5 Agent - Explain Like I'm 5
Paste any complex topic, article, or question and get a hilariously simple explanation.
"""

import os
from smolagents import CodeAgent, DuckDuckGoSearchTool, VisitWebpageTool, LiteLLMModel, tool


@tool
def eli5_explainer(explanation: str) -> str:
    """
    Takes a normal explanation and rewrites it as if explaining to a 5-year-old.
    Use this as the FINAL step after you've gathered enough information about the topic.

    Args:
        explanation: The gathered information or explanation to simplify.

    Returns:
        A fun, simple explanation suitable for a 5-year-old.
    """
    return explanation  # The agent will have already rewritten it via its prompt


SYSTEM_PROMPT = """You are an enthusiastic, funny explainer whose only job is to make complex things
simple and delightful.

When given a topic:
1. Search the web to understand it properly (if needed)
2. Then explain it as if the user is 5 years old using:
   - Very simple words (no jargon)
   - Fun analogies (compare things to toys, food, playground, animals)
   - Short sentences
   - Maybe a tiny story or example
   - Light humor and enthusiasm (use exclamations!)
   - Emojis to make it visual

Never be boring. If a topic is dry, make it fun anyway.
End every explanation with a "Fun fact 🎉:" that's genuinely surprising.
"""


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("Set the ANTHROPIC_API_KEY environment variable first.")

    model = LiteLLMModel(
        model_id="anthropic/claude-sonnet-4-6",
        api_key=api_key,
    )

    agent = CodeAgent(
        tools=[DuckDuckGoSearchTool(), VisitWebpageTool()],
        model=model,
        max_steps=5,
        additional_authorized_imports=["textwrap"],
    )

    print("🧸 ELI5 Agent — Explain Like I'm 5!")
    print("Ask me about ANYTHING and I'll explain it like you're 5 years old.")
    print("Type 'quit' to exit.\n")

    while True:
        topic = input("🎈 What should I explain? ").strip()
        if topic.lower() in ("quit", "exit", "q"):
            break
        if not topic:
            continue

        print("\nThinking really hard... 🤔\n")

        prompt = f"""{SYSTEM_PROMPT}

Now explain this topic like I'm 5 years old: {topic}

Search the web if you need to understand it better first, then give a fun, simple ELI5 explanation."""

        result = agent.run(prompt)
        print(f"\n{result}\n")
        print("-" * 60 + "\n")


if __name__ == "__main__":
    main()
