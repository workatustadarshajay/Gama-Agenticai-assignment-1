from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings


load_dotenv()


@dataclass(frozen=True)
class Settings:
    openrouter_api_key: str
    openrouter_base_url: str
    openrouter_chat_model: str
    openrouter_embedding_model: str
    chroma_persist_dir: str
    chroma_collection: str
    top_k: int


def get_settings() -> Settings:
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise ValueError("OPENROUTER_API_KEY is required. Set it in your environment or .env file.")

    # LangSmith is optional, but enabled when a key is present.
    langsmith_api_key = os.getenv("LANGSMITH_API_KEY", "").strip()
    if langsmith_api_key:
        os.environ.setdefault("LANGCHAIN_TRACING_V2", "true")
        os.environ.setdefault("LANGCHAIN_API_KEY", langsmith_api_key)
        os.environ.setdefault(
            "LANGCHAIN_PROJECT",
            os.getenv("LANGSMITH_PROJECT", "ai-knowledge-assistant"),
        )

    return Settings(
        openrouter_api_key=api_key,
        openrouter_base_url=os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
        openrouter_chat_model=os.getenv("OPENROUTER_CHAT_MODEL", "google/gemma-4-31b-it:free"),
        openrouter_embedding_model=os.getenv("OPENROUTER_EMBEDDING_MODEL", "text-embedding-3-small"),
        chroma_persist_dir=os.getenv("CHROMA_PERSIST_DIR", "./embeddings"),
        chroma_collection=os.getenv("CHROMA_COLLECTION", "ai-knowledge-base"),
        top_k=int(os.getenv("TOP_K", "3")),
    )


def get_llm() -> ChatOpenAI:
    settings = get_settings()
    return ChatOpenAI(
        model=settings.openrouter_chat_model,
        api_key=settings.openrouter_api_key,
        base_url=settings.openrouter_base_url,
        temperature=0.2,
    )


def get_embeddings() -> OpenAIEmbeddings:
    settings = get_settings()
    return OpenAIEmbeddings(
        model=settings.openrouter_embedding_model,
        api_key=settings.openrouter_api_key,
        base_url=settings.openrouter_base_url,
    )
