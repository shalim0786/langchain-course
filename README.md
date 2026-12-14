# LangChain & Agentic AI Engineering Portfolio

Hands-on implementations of production Agentic AI workflows, tool-calling architectures, and Retrieval-Augmented Generation (RAG) pipelines built with LangChain, LangGraph, Gemini, Groq, and Pinecone.

## Repository Branches (Course Projects)

| Project Branch | Description | Key Stack |
| :--- | :--- | :--- |
| [`project/prompt-chaining-summarizer`](https://github.com/shalim0786/langchain-course/tree/project/prompt-chaining-summarizer) | LCEL PromptTemplate & Gemini entity summarizer chain | LangChain LCEL, Gemini 3.8 Flash, `uv` |
| [`project/search-agent`](https://github.com/shalim0786/langchain-course/tree/project/search-agent) | Web search agent with Pydantic structured output enforcement | LangChain, Tavily, Groq, Pydantic |
| [`project/agents-under-the-hood`](https://github.com/shalim0786/langchain-course/tree/project/agents-under-the-hood) | Custom tool-calling agent with recursion limits & rate-limit backoff | LangChain/LangGraph, Groq |
| [`project/rag-gist`](https://github.com/shalim0786/langchain-course/tree/project/rag-gist) | End-to-end RAG pipeline comparing Raw LLM, Manual Retrieval & LCEL | Gemini Embeddings, Pinecone, LCEL |
| [`project/code-interpreter`](https://github.com/shalim0786/langchain-course/tree/project/code-interpreter) | Python code execution & data analysis agent | LangChain, Python REPL, Groq |

## Quick Start
~~~bash
git clone https://github.com/shalim0786/langchain-course.git
cd langchain-course
git checkout project/rag-gist
uv sync
~~~
