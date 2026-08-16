from fastapi import FastAPI

from app.database import Base, engine
from app.routers import logs, services

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Distributed AI Observability Platform",
    version="0.1.0",
    description="First service: service registry and log ingestion API.",
)

app.include_router(services.router)
app.include_router(logs.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}
