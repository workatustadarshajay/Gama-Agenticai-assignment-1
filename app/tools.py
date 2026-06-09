from __future__ import annotations

from langchain_core.tools import tool

from app.retriever import retrieve_context


@tool
def search_knowledge(query: str) -> str:
    """Search the vector knowledge base and return relevant snippets."""
    context, chunks = retrieve_context(query)
    if not chunks:
        return "No relevant documents found."
    return context


@tool
def calculator(expression: str) -> str:
    """Evaluate a basic arithmetic expression like 12 * (3 + 1)."""
    safe_globals = {"__builtins__": {}}
    safe_locals: dict[str, object] = {}
    try:
        value = eval(expression, safe_globals, safe_locals)
        return str(value)
    except Exception as exc:
        return f"Could not evaluate expression: {exc}"


TOOLS = [search_knowledge, calculator]
