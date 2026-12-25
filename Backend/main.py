from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from app.workflow.graph import run_incident_graph

app = FastAPI(
    title="IncidentIQ API",
    description="AI-powered incident troubleshooting copilot",
    version="1.0.0"
)

# Allow React frontend to call this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request & Response schemas
class IncidentRequest(BaseModel):
    question: str


class IncidentResponse(BaseModel):
    question: str
    answer: str
    is_supported: bool
    retry_count: int
    sources: list[str]


@app.get("/")
def home():
    return {"message": "IncidentIQ API is running!"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/api/troubleshoot", response_model=IncidentResponse)
def troubleshoot_incident(payload: IncidentRequest):
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    try:
        result = run_incident_graph(question)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Workflow failed: {str(e)}")

    sources = sorted({
        doc.metadata.get("source", "Unknown source")
        for doc in result.get("documents", [])
    })

    return IncidentResponse(
        question=question,
        answer=result.get("answer", ""),
        is_supported=result.get("is_supported", False),
        retry_count=result.get("retry_count", 0),
        sources=sources
    )