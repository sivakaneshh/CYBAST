from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.dependencies.db import get_db
from app.dependencies.auth import get_current_user
from app.schemas.incident import IncidentCreate, IncidentUpdate, IncidentResponse
from app.repositories.incident import IncidentRepository
from app.services.incident import IncidentService
from app.models.user import User

router = APIRouter(prefix="/incidents", tags=["Incidents"])

def get_incident_service(db: Session = Depends(get_db)):
    repo = IncidentRepository(db)
    return IncidentService(repo)

@router.post("/", response_model=IncidentResponse, status_code=status.HTTP_201_CREATED)
def create_incident(
    incident: IncidentCreate, 
    service: IncidentService = Depends(get_incident_service),
    current_user: User = Depends(get_current_user)
):
    return service.create_incident(incident, current_user.id)

@router.get("/", response_model=List[IncidentResponse])
def list_incidents(
    service: IncidentService = Depends(get_incident_service),
    current_user: User = Depends(get_current_user)
):
    return service.get_all_incidents()

@router.get("/{id}", response_model=IncidentResponse)
def get_incident(
    id: int, 
    service: IncidentService = Depends(get_incident_service),
    current_user: User = Depends(get_current_user)
):
    incident = service.get_incident(id)
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return incident

@router.put("/{id}", response_model=IncidentResponse)
def update_incident(
    id: int, 
    incident: IncidentUpdate, 
    service: IncidentService = Depends(get_incident_service),
    current_user: User = Depends(get_current_user)
):
    db_incident = service.get_incident(id)
    if not db_incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    if db_incident.reporter_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this incident")
    return service.update_incident(id, incident)

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_incident(
    id: int, 
    service: IncidentService = Depends(get_incident_service),
    current_user: User = Depends(get_current_user)
):
    db_incident = service.get_incident(id)
    if not db_incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    if db_incident.reporter_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this incident")
    service.delete_incident(id)
    return None
