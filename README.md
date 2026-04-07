# ELI5 Agent — Explain Like I'm 5

An AI agent built with Claude + smolagents that explains any complex topic as if you're 5 years old.

Give it anything — quantum physics, the stock market, how the internet works — and it searches the web to understand it, then explains it with simple words, fun analogies, emojis, and a surprising fun fact.

## How it works

- Uses [smolagents](https://github.com/huggingface/smolagents) to orchestrate a Claude-powered agent
- Searches the web with DuckDuckGo (no API key needed)
- Visits pages to gather real information
- Claude rewrites it all in ELI5 style — simple, fun, and emoji-filled

## Setup

```bash
pip install smolagents anthropic litellm ddgs
export ANTHROPIC_API_KEY=your_key_here
python3 eli5_agent.py
```

## Example

```
🎈 What should I explain? quantum entanglement

Okay so you know how you have a best friend? 🧑‍🤝‍🧑
Imagine if you and your friend had magic gloves...
```
