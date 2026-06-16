from sqlalchemy.orm import Session
from app.models.incident import Incident
from app.schemas.incident import IncidentCreate, IncidentUpdate

class IncidentRepository:
    def __init__(self, db: Session):
        self.db = db

    def create(self, incident: IncidentCreate, reporter_id: int):
        db_incident = Incident(**incident.model_dump(), reporter_id=reporter_id)
        self.db.add(db_incident)
        self.db.commit()
        self.db.refresh(db_incident)
        return db_incident

    def get_all(self):
        return self.db.query(Incident).all()

    def get_by_id(self, incident_id: int):
        return self.db.query(Incident).filter(Incident.id == incident_id).first()

    def update(self, incident_id: int, incident: IncidentUpdate):
        db_incident = self.get_by_id(incident_id)
        if db_incident:
            update_data = incident.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                setattr(db_incident, key, value)
            self.db.commit()
            self.db.refresh(db_incident)
        return db_incident

    def delete(self, incident_id: int):
        db_incident = self.get_by_id(incident_id)
        if db_incident:
            self.db.delete(db_incident)
            self.db.commit()
            return True
        return False
