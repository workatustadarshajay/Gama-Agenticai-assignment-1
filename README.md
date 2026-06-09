# AI Engineering Knowledge Assistant

An end-to-end capstone project that demonstrates:

- RAG (Retrieval Augmented Generation)
- Vector storage with ChromaDB
- Tool-calling agent behavior
- LangGraph orchestration workflow
- FastAPI backend
- Streamlit frontend
- LangSmith observability

## Tech Stack

- Python
- LangChain
- LangGraph
- ChromaDB
- OpenRouter (LLM + embeddings)
- FastAPI
- Streamlit
- LangSmith

## Model Configuration

Chat model is configured to use:

- `google/gemma-4-31b-it:free`

Default embedding model:

- `text-embedding-3-small`

Both are configurable via `.env` values.

## Project Structure

```text
ai-knowledge-assistant/
├── data/
├── embeddings/
├── app/
├── logs/
├── docs/
├── requirements.txt
└── README.md
```

## Setup

1. Create and activate virtual environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Copy `.env.example` to `.env` and set keys:

- `OPENROUTER_API_KEY`
- `LANGSMITH_API_KEY` (optional but recommended)

## Run

1. Build embeddings:

```bash
python -m app.ingest
```

2. Start API:

```bash
uvicorn app.api:app --reload
```

3. Start UI (new terminal):

```bash
streamlit run app/ui.py
```

## API Example

`POST /ask`

```json
{
  "question": "What is RAG?"
}
```

## Demo Queries

- What is RAG?
- How do AI agents use tools?
- Explain LangChain.
- Compare RAG and fine-tuning.

## Observability

When `LANGSMITH_API_KEY` is set, LangSmith traces are enabled automatically for execution monitoring and tool-level visibility.

## Evidence Checklist

- Architecture diagram: `docs/architecture.mmd`
- Evidence index: `docs/evidence.md`
- Retrieval + reasoning logs: `logs/retrieval_reasoning_demo.log`
- Example queries + responses: `docs/example_queries_and_responses.md`
- Workflow implementation documentation: `docs/report.md`
- UI screenshots (to add after running app)
- LangSmith trace screenshots (to add after running with API key)
