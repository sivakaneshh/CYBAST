from app.repositories.incident import IncidentRepository
from app.schemas.incident import IncidentCreate, IncidentUpdate
from app.services.vector import VectorService

class IncidentService:
    def __init__(self, repository: IncidentRepository):
        self.repository = repository
        self.vector_service = VectorService()

    def create_incident(self, incident: IncidentCreate, reporter_id: int):
        db_incident = self.repository.create(incident, reporter_id)
        
        # Vectorize for RAG
        content = f"Title: {db_incident.title}\nDescription: {db_incident.description}\nSeverity: {db_incident.severity}"
        metadata = {
            "id": db_incident.id,
            "severity": db_incident.severity,
            "status": db_incident.status
        }
        self.vector_service.add_incident(db_incident.id, content, metadata)
        
        return db_incident

    def get_all_incidents(self):
        return self.repository.get_all()

    def get_incident(self, incident_id: int):
        return self.repository.get_by_id(incident_id)

    def update_incident(self, incident_id: int, incident: IncidentUpdate):
        db_incident = self.repository.update(incident_id, incident)
        if db_incident:
            # Update vector DB (overwrite)
            content = f"Title: {db_incident.title}\nDescription: {db_incident.description}\nSeverity: {db_incident.severity}"
            metadata = {
                "id": db_incident.id,
                "severity": db_incident.severity,
                "status": db_incident.status
            }
            self.vector_service.add_incident(db_incident.id, content, metadata)
        return db_incident

    def delete_incident(self, incident_id: int):
        success = self.repository.delete(incident_id)
        if success:
            self.vector_service.delete_incident(incident_id)
        return success
