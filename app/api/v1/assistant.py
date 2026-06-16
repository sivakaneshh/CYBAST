from fastapi import APIRouter, Depends
from app.services.ai import AIService
from pydantic import BaseModel
from app.dependencies.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/assistant", tags=["Assistant"])

class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    response: str

@router.post("/ask", response_model=QueryResponse)
def ask_assistant(
    request: QueryRequest, 
    current_user: User = Depends(get_current_user)
):
    ai_service = AIService()
    response = ai_service.get_security_advice(request.query)
    return {"response": response}
