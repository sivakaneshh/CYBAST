from pydantic import BaseModel
from typing import Optional

class IncidentBase(BaseModel):
    title: str
    description: Optional[str] = None
    severity: str = "low"
    status: str = "open"

class IncidentCreate(IncidentBase):
    pass

class IncidentUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    severity: Optional[str] = None
    status: Optional[str] = None

class IncidentResponse(IncidentBase):
    id: int
    reporter_id: int

    class Config:
        from_attributes = True
