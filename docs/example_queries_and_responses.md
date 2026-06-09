# Example Queries and Responses

These examples are aligned with the project dataset and workflow.

## Query 1
Question: What is RAG?

Response:
RAG stands for Retrieval Augmented Generation. It improves LLM outputs by retrieving relevant external context from a vector database and providing that context to the model before generation. This produces more grounded responses and lowers hallucination risk. [rag.txt]

## Query 2
Question: How do AI agents use tools?

Response:
AI agents use tools to perform actions outside direct text generation. Typical tools include retrieval for factual knowledge, calculators for exact arithmetic, and APIs for system actions. In this implementation, the agent can call search_knowledge and calculator tools. [agents.txt]

## Query 3
Question: Explain LangChain.

Response:
LangChain is a framework for building LLM-powered applications. It provides components for prompts, models, tools, retrieval, and orchestration workflows. In this project, LangChain is used for tool definitions, embeddings, and model invocation. [langchain.txt]

## Query 4
Question: What is 27 * (8 + 5)?

Response:
351
