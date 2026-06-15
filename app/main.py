from fastapi import FastAPI
from app.api.v1 import health, incidents

app=FastAPI(
    title="CYBAST",
    version="1.0.0"
)

app.include_router(health.router, prefix="/api/v1")
app.include_router(incidents.router, prefix="/api/v1")

@app.get("/")
def root():
    return {"message":"hello world"}


