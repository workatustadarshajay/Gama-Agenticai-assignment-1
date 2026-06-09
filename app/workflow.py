from __future__ import annotations

from pathlib import Path
from typing import TypedDict

from langchain_core.messages import HumanMessage, SystemMessage
from langgraph.graph import END, START, StateGraph

from app.agent_executor import build_agent_executor
from app.config import get_llm
from app.retriever import retrieve_context


class WorkflowState(TypedDict, total=False):
    query: str
    retrieved_context: str
    retrieved_chunks: list[dict]
    answer: str


agent_executor = build_agent_executor()


def retrieve_node(state: WorkflowState) -> WorkflowState:
    query = state["query"]
    context, chunks = retrieve_context(query)

    log_dir = Path("logs")
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "retrieval.log"
    with log_file.open("a", encoding="utf-8") as f:
        f.write(f"\nQuery: {query}\n")
        for chunk in chunks:
            f.write(f"Chunk {chunk['rank']} [{chunk['source']}]: {chunk['content'][:180]}\n")

    return {"retrieved_context": context, "retrieved_chunks": chunks}


def reason_node(state: WorkflowState) -> WorkflowState:
    query = state["query"]
    context = state.get("retrieved_context", "")

    llm = get_llm()
    system_prompt = (
        "You are an AI Engineering Knowledge Assistant. "
        "Use retrieved context as primary grounding and call tools when useful. "
        "If context is insufficient, say that clearly."
    )
    user_prompt = (
        f"Question: {query}\n\n"
        f"Retrieved Context:\n{context}\n\n"
        "Return 4-8 concise lines and include short citations like [rag.txt]."
    )

    baseline = llm.invoke([SystemMessage(content=system_prompt), HumanMessage(content=user_prompt)])

    agent_input = (
        f"Question: {query}\n"
        "Use the search_knowledge tool if it improves grounding. "
        "If the user asks for math, use calculator.\n"
        f"Initial Retrieved Context:\n{context}"
    )
    agent_result = agent_executor.invoke({"input": agent_input})
    answer = agent_result.get("output") or baseline.content
    return {"answer": answer}


def build_workflow():
    graph = StateGraph(WorkflowState)
    graph.add_node("retrieve", retrieve_node)
    graph.add_node("reason", reason_node)
    graph.add_edge(START, "retrieve")
    graph.add_edge("retrieve", "reason")
    graph.add_edge("reason", END)
    return graph.compile()
