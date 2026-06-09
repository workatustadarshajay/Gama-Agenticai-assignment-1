from __future__ import annotations

from typing import Any

from langchain_chroma import Chroma

from app.config import get_embeddings, get_settings


def get_vector_store() -> Chroma:
    settings = get_settings()
    return Chroma(
        persist_directory=settings.chroma_persist_dir,
        embedding_function=get_embeddings(),
        collection_name=settings.chroma_collection,
    )


def get_retriever():
    settings = get_settings()
    return get_vector_store().as_retriever(search_kwargs={"k": settings.top_k})


def retrieve_context(query: str) -> tuple[str, list[dict[str, Any]]]:
    retriever = get_retriever()
    docs = retriever.invoke(query)

    chunks = []
    for i, doc in enumerate(docs, start=1):
        chunks.append(
            {
                "rank": i,
                "source": doc.metadata.get("source", "unknown"),
                "content": doc.page_content,
            }
        )

    context = "\n\n".join(
        [f"[Source: {chunk['source']}]\n{chunk['content']}" for chunk in chunks]
    )
    return context, chunks
