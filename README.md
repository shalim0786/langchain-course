# Retrieval-Augmented Generation (RAG) Pipeline with LCEL, Gemini & Pinecone

End-to-end RAG implementation demonstrating document ingestion, vector indexing in Pinecone, and a side-by-side comparison of raw LLM generation vs. manual retrieval vs. LangChain Expression Language (LCEL) chains.

## Architecture & Implementations
- **Embeddings & LLM:** `GoogleGenerativeAIEmbeddings` (`gemini-embedding-001`) + `ChatGoogleGenerativeAI` (`gemini-3.5-flash-lite`).
- **Vector Store:** Pinecone (`PineconeVectorStore`) with top-`k=3` semantic retrieval.
- **Three-Stage Comparison (`src/rag/main.py`):**
  1. **Raw LLM Invocation:** Baseline response without external context.
  2. **Manual Retrieval Chain:** Imperative context formatting and prompt injection.
  3. **LCEL Pipeline:** Declarative composition using `RunnablePassthrough.assign`, `ChatPromptTemplate`, and `StrOutputParser`.

## Setup & Run
1. Configure `.env`:
~~~env
GEMINI_API_KEY=your_gemini_api_key
PINECONE_API_KEY=your_pinecone_api_key
INDEX_NAME=your_pinecone_index_name
~~~
2. Ingest documents & run retrieval:
~~~bash
uv sync
uv run python src/rag/ingestion.py
uv run python src/rag/main.py
~~~
