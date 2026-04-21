from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.database import engine, Base
import app.models  # ensure all models are registered

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Quebeck — Controle de Ativos",
    description="Sistema de gestão de equipamentos, contratos e inventário",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)


@app.get("/health")
def health():
    return {"status": "ok"}
