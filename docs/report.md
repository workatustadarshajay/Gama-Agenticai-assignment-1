# Capstone Report: AI Engineering Knowledge Assistant

## 1. Problem Statement
Build an AI assistant that answers AI engineering questions using grounded retrieval and agentic reasoning.

## 2. System Design
- Ingestion pipeline converts local text corpus into vector embeddings.
- ChromaDB stores vectors persistently.
- LangGraph orchestrates retrieval and reasoning nodes.
- A tool-calling agent can use:
  - `search_knowledge` for additional retrieval
  - `calculator` for deterministic arithmetic
- FastAPI exposes `/ask` endpoint.
- Streamlit provides an interactive UI.

### 2.1 Workflow Implementation Details
1. `app/ingest.py` loads `data/*.txt`, splits chunks (500/50), and persists vectors to Chroma.
2. `app/retriever.py` performs top-k semantic retrieval and returns both context and chunk metadata.
3. `app/workflow.py` runs LangGraph with two nodes:
  - `retrieve_node`: retrieves chunks and writes retrieval evidence to logs.
  - `reason_node`: prompts the OpenRouter model and allows tool-calling behavior.
4. `app/agent_executor.py` creates a LangChain tool-calling agent.
5. `app/tools.py` exposes `search_knowledge` and `calculator`.
6. `app/api.py` exposes `POST /ask` and returns answer + retrieved chunks.
7. `app/ui.py` sends query to API and displays answer and retrieval evidence.

## 3. Technologies Used
- Python, FastAPI, Streamlit
- LangChain, LangGraph, ChromaDB
- OpenRouter model access
- LangSmith observability

## 4. Retrieval and Grounding
- Top-k retrieval from ChromaDB.
- Retrieved chunks are logged to `logs/retrieval.log`.
- Responses include source-aware grounding.

## 5. Observability
- LangSmith traces enabled with `LANGSMITH_API_KEY`.
- Captures execution path, tool calls, and timing.

## 6. Demo Queries and Results
1. What is RAG?
2. How do AI agents use tools?
3. Explain LangChain.

Sample outputs are documented in:
- `docs/example_queries_and_responses.md`

Reasoning and retrieval trace logs are documented in:
- `logs/retrieval_reasoning_demo.log`

## 6.1 Evidence Mapping
- Architecture diagram: `docs/architecture.mmd`
- Retrieval/reasoning logs: `logs/retrieval_reasoning_demo.log`
- Query/response evidence: `docs/example_queries_and_responses.md`
- Workflow documentation: this report + `docs/evidence.md`

## 7. Limitations and Future Work
- Add larger corpus and PDF/web ingestion.
- Add reranking and evaluation metrics.
- Add authentication and role-based access.
