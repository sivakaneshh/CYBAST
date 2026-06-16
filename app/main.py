from fastapi import FastAPI
from app.api.v1 import health, incidents, auth, assistant
from app.db.database import engine, Base
# Import models to ensure they are registered with Base
from app.models.user import User
from app.models.incident import Incident

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CYBAST",
    description="Incident Management System",
    version="1.0.0"
)

app.include_router(auth.router, prefix="/api/v1")
app.include_router(incidents.router, prefix="/api/v1")
app.include_router(assistant.router, prefix="/api/v1")
app.include_router(health.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message": "Welcome to CYBAST Incident Management System"}
