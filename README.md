# LCEL Prompt Chaining & Entity Summarizer

Foundational LangChain Expression Language (LCEL) pipeline that chains a dynamic `PromptTemplate` with `ChatGoogleGenerativeAI` (`gemini-3.8-flash`) to generate structured person summaries and key facts with LangSmith tracing support.

## Key Features
- **LCEL Pipe Composition:** Chains `PromptTemplate` directly into `ChatGoogleGenerativeAI` using `prompt | llm`.
- **Deterministic Generation:** Configured with `temperature=0` on `gemini-3.8-flash`.
- **Response Normalization:** Handles both string and structured list-block outputs from Gemini responses.

## Setup & Run
1. Configure `.env`:
~~~env
GOOGLE_API_KEY=your_gemini_api_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your_langsmith_api_key
~~~
2. Install dependencies & run:
~~~bash
uv sync
uv run python src/prompt_summarizer/main.py
~~~
