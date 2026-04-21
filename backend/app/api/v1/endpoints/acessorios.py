from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone

from app.database import get_db
from app.models.acessorio import Acessorio
from app.schemas.acessorio import AcessorioCreate, AcessorioUpdate, AcessorioOut

router = APIRouter(prefix="/acessorios", tags=["acessórios"])


@router.get("/", response_model=List[AcessorioOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Acessorio).filter(Acessorio.deleted_at == None).all()


@router.post("/", response_model=AcessorioOut, status_code=201)
def criar(payload: AcessorioCreate, db: Session = Depends(get_db)):
    obj = Acessorio(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=AcessorioOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Acessorio).filter(Acessorio.id == id, Acessorio.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Acessório não encontrado")
    return obj


@router.patch("/{id}", response_model=AcessorioOut)
def atualizar(id: int, payload: AcessorioUpdate, db: Session = Depends(get_db)):
    obj = db.query(Acessorio).filter(Acessorio.id == id, Acessorio.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Acessório não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    obj = db.query(Acessorio).filter(Acessorio.id == id, Acessorio.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Acessório não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()
