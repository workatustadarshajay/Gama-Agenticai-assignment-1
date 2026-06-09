from __future__ import annotations

import os

import requests
import streamlit as st


st.set_page_config(page_title="AI Knowledge Assistant", page_icon="🧠", layout="wide")
st.title("AI Engineering Knowledge Assistant")
st.caption("RAG + LangGraph + OpenRouter + ChromaDB")

api_base_url = os.getenv("API_BASE_URL", "http://localhost:8000")

query = st.text_input("Ask a question", placeholder="What is RAG and why is it useful?")

if st.button("Submit", use_container_width=True):
    if not query.strip():
        st.warning("Please enter a question.")
    else:
        with st.spinner("Thinking..."):
            response = requests.post(
                f"{api_base_url}/ask",
                json={"question": query},
                timeout=120,
            )
        if response.ok:
            payload = response.json()
            st.subheader("Answer")
            st.write(payload.get("answer", ""))

            chunks = payload.get("retrieved_chunks", [])
            st.subheader("Retrieved Chunks")
            if chunks:
                for chunk in chunks:
                    with st.expander(f"#{chunk['rank']} - {chunk['source']}"):
                        st.write(chunk["content"])
            else:
                st.info("No chunks retrieved.")
        else:
            st.error(f"Request failed: {response.status_code} - {response.text}")
