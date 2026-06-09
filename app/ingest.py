from __future__ import annotations

from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

from app.config import get_embeddings, get_settings


def load_documents(data_dir: Path):
    docs = []
    for file_path in sorted(data_dir.glob("*.txt")):
        loaded = TextLoader(str(file_path), encoding="utf-8").load()
        for doc in loaded:
            doc.metadata["source"] = file_path.name
        docs.extend(loaded)
    return docs


def build_vector_store() -> int:
    settings = get_settings()
    data_dir = Path("data")
    if not data_dir.exists():
        raise FileNotFoundError("data directory not found. Create data/*.txt first.")

    documents = load_documents(data_dir)
    if not documents:
        raise ValueError("No .txt files found in data directory.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_documents(documents)

    Chroma.from_documents(
        documents=chunks,
        embedding=get_embeddings(),
        persist_directory=settings.chroma_persist_dir,
        collection_name=settings.chroma_collection,
    )
    return len(chunks)


if __name__ == "__main__":
    chunk_count = build_vector_store()
    print(f"Ingestion complete. Stored {chunk_count} chunks.")
