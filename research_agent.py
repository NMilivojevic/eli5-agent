"""
Web Research Agent using Claude + smolagents
Give it a question, it searches the web and returns a researched answer.
"""

import os
from smolagents import CodeAgent, DuckDuckGoSearchTool, VisitWebpageTool, LiteLLMModel

def main():
    # Load API key from env
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise ValueError("Set the ANTHROPIC_API_KEY environment variable first.")

    # Use Claude via smolagents' built-in Anthropic model wrapper
    model = LiteLLMModel(
        model_id="anthropic/claude-sonnet-4-6",
        api_key=api_key,
    )

    # CodeAgent can write and execute Python to chain tools together
    agent = CodeAgent(
        tools=[DuckDuckGoSearchTool(), VisitWebpageTool()],
        model=model,
        max_steps=6,
    )

    print("Web Research Agent (powered by Claude + smolagents)")
    print("Type 'quit' to exit.\n")

    while True:
        question = input("Your question: ").strip()
        if question.lower() in ("quit", "exit", "q"):
            break
        if not question:
            continue

        print("\nResearching...\n")
        result = agent.run(question)
        print(f"\nAnswer:\n{result}\n")
        print("-" * 60 + "\n")


if __name__ == "__main__":
    main()
