# Evidence Pack

This file indexes the required capstone evidence artifacts.

## 1) Architecture Diagram of Agent Workflow

See:
- `docs/architecture.mmd`

Mermaid view:

```mermaid
flowchart TD
    U[User Query] --> G[LangGraph Workflow]
    G --> R[Retrieve Node]
    R --> C[(ChromaDB Vector Store)]
    C --> D[Retrieved Chunks]
    D --> A[Reason Node]
    A --> T[Tool Calling Agent]
    T --> L[OpenRouter LLM: google/gemma-4-31b-it:free]
    L --> F[Final Answer]

    T -. optional .-> K[search_knowledge tool]
    T -. optional .-> M[calculator tool]
```

## 2) Logs Demonstrating Retrieval and Reasoning

See:
- `logs/retrieval_reasoning_demo.log`

The log includes query input, retrieved chunks, reason node prompt construction, and final answer output.

## 3) Example Queries and Responses

See:
- `docs/example_queries_and_responses.md`

Includes sample inputs used in demo and representative outputs.

## 4) Documentation of Workflow Implementation

See:
- `docs/report.md`

The report includes end-to-end workflow implementation details for ingestion, retrieval, reasoning, agent tools, API, and UI.
