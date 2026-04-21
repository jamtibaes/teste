from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone

from app.database import get_db
from app.models.reserva import Reserva, ReservaItem
from app.schemas.reserva import ReservaCreate, ReservaUpdate, ReservaOut

router = APIRouter(prefix="/reservas", tags=["reservas"])


@router.get("/", response_model=List[ReservaOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Reserva).filter(Reserva.deleted_at == None).order_by(Reserva.data_reserva.desc()).all()


@router.post("/", response_model=ReservaOut, status_code=201)
def criar(payload: ReservaCreate, db: Session = Depends(get_db)):
    itens = payload.itens or []
    data = payload.model_dump(exclude={"itens"})
    obj = Reserva(**data)
    db.add(obj)
    db.flush()
    for item in itens:
        db.add(ReservaItem(reserva_id=obj.id, **item.model_dump()))
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=ReservaOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Reserva).filter(Reserva.id == id, Reserva.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Reserva não encontrada")
    return obj


@router.patch("/{id}", response_model=ReservaOut)
def atualizar(id: int, payload: ReservaUpdate, db: Session = Depends(get_db)):
    obj = db.query(Reserva).filter(Reserva.id == id, Reserva.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Reserva não encontrada")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    obj = db.query(Reserva).filter(Reserva.id == id, Reserva.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Reserva não encontrada")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()


@router.post("/{id}/sugerir-kit")
async def sugerir_kit(id: int, db: Session = Depends(get_db)):
    from app.services.ai_service import sugerir_kit as ai_sugerir_kit
    obj = db.query(Reserva).filter(Reserva.id == id, Reserva.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Reserva não encontrada")

    sugestoes = []
    for item in obj.itens:
        sugestao = await ai_sugerir_kit(db, item.produto_id, item.quantidade)
        sugestoes.append({"produto_id": item.produto_id, "quantidade": item.quantidade, "kit": sugestao})
    return {"reserva_id": id, "sugestoes": sugestoes}
