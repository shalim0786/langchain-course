# Python Code Interpreter Agent (LangChain + Python REPL + Groq)

An autonomous code-execution agent that writes, runs, and verifies Python scripts dynamically using LangChain's `PythonAstREPLTool` for mathematical modeling and data analysis.

## Key Features
- **Dynamic Code Execution:** Evaluates generated Python expressions and multi-step scripts via `PythonAstREPLTool`.
- **Reasoning + Execution Loop:** Combines `ChatGroq` (`openai/gpt-oss-120b`) with tool-calling guardrails to verify numerical outputs rather than relying on token prediction.

## Setup & Run
1. Install `langchain-experimental` and configure `.env`:
~~~bash
uv add langchain-experimental
~~~
~~~env
GROQ_API_KEY=your_groq_api_key
~~~
2. Run the agent:
~~~bash
uv run python src/code_interpreter/main.py
~~~
