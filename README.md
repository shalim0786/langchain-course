# Agents Under the Hood: Custom Tool Loops, Recursion Limits & Retry Architecture

Deep dive into how LangChain/LangGraph agents execute tool calls under the hood, featuring custom `@tool` definitions, system prompt guardrails, recursion limits, and exponential backoff retry logic.

## Key Features
- **Custom Tool Execution:** Implements custom `@tool` functions with strict single-call guardrails via `system_prompt`.
- **Execution Control:** Bounds agent loop iterations using `recursion_limit=8` to prevent infinite tool-calling cycles.
- **Resilient Rate-Limit Handling:** Custom `invoke_with_retry` wrapper parsing API `retry in Xs` headers alongside exponential backoff for `ModelAPIError` and `ModelRateLimitError`.

## Setup & Run
1. Configure `.env`:
~~~env
GROQ_API_KEY=your_groq_api_key
~~~
2. Install dependencies & run:
~~~bash
uv sync
uv run python src/langraph/main.py
~~~
