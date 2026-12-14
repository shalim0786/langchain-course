# Structured Web Search Agent (LangChain + Tavily + Groq)

An autonomous web search agent built with LangChain that retrieves real-time search results using Tavily and enforces type-safe structured outputs via Pydantic schemas.

## Key Features
- **Real-Time Web Search:** Integrates `TavilySearch` tool with LangChain's `create_agent` workflow.
- **Structured Output Parsing:** Uses `with_structured_output(AgentResponse)` and Pydantic `BaseModel` (`answer` + cited `sources` URLs) to enforce deterministic JSON/object responses.
- **High-Speed Inference:** Powered by Groq (`openai/gpt-oss-120b`) with `temperature=0`.

## Setup & Run
1. Configure `.env`:
~~~env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
~~~
2. Install dependencies & run:
~~~bash
uv sync
uv run python src/search_agent/main.py
~~~
