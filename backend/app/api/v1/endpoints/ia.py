from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.services import ai_service

router = APIRouter(prefix="/ia", tags=["IA"])


@router.post("/sugerir-kit")
async def sugerir_kit(payload: dict, db: Session = Depends(get_db)):
    return await ai_service.sugerir_kit(
        db,
        produto_id=payload["produto_id"],
        quantidade=payload.get("quantidade", 1),
        contexto_adicional=payload.get("contexto", ""),
    )


@router.post("/buscar-por-atributos")
async def buscar_por_atributos(payload: dict, db: Session = Depends(get_db)):
    resultados = await ai_service.buscar_por_atributos(db, payload.get("query", ""))
    return {"resultados": resultados}
