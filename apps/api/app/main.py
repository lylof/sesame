from fastapi import FastAPI
from app.api.api_v1.api import api_router

app = FastAPI(
    title="Sésame API",
    description="API pour l'agent de veille d'emploi automatisé Sésame",
    version="1.0.0"
)

app.include_router(api_router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Bienvenue sur l'API Sésame"}