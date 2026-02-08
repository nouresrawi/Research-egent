from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List, Optional
from .agent import run_research_pipeline

app = FastAPI()
class ChatMessage(BaseModel):
    role: str
    content: str

class ResearchRequest(BaseModel):
    query: str
    session_id: Optional[str] = "default_user"
    llm_provider: Optional[str] = "openrouter"  
    search_provider: Optional[str] = "serper"  

@app.post("/research")
def conduct_research(request: ResearchRequest):
    session_id = request.session_id if hasattr(request, 'session_id') else "default_session"
    print(f"Received research request: {request.query}")
    
    report = run_research_pipeline(
        query=request.query,
        session_id=session_id,
        llm_provider=request.llm_provider,
        search_provider=request.search_provider
    )
    
    return {"report": report, "provider_info": {
        "llm": request.llm_provider,
        "search": request.search_provider,
        "session_id": session_id
    }}