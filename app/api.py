from __future__ import annotations

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

from app.workflow import build_workflow


app = FastAPI(title="AI Engineering Knowledge Assistant", version="1.0.0")
workflow = build_workflow()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class AskRequest(BaseModel):
    question: str = Field(..., min_length=3, description="User query")


class AskResponse(BaseModel):
    question: str
    answer: str
    retrieved_chunks: list[dict]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse)
def ask(request: AskRequest) -> AskResponse:
    try:
        result = workflow.invoke({"query": request.question})
        return AskResponse(
            question=request.question,
            answer=result.get("answer", "No answer generated."),
            retrieved_chunks=result.get("retrieved_chunks", []),
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Workflow failed: {exc}") from exc
