from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone

from app.database import get_db
from app.models.localizacao import Localizacao
from app.schemas.localizacao import LocalizacaoCreate, LocalizacaoUpdate, LocalizacaoOut

router = APIRouter(prefix="/localizacoes", tags=["localizações"])


@router.get("/", response_model=List[LocalizacaoOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Localizacao).filter(Localizacao.deleted_at == None, Localizacao.localizacao_pai_id == None).all()


@router.post("/", response_model=LocalizacaoOut, status_code=201)
def criar(payload: LocalizacaoCreate, db: Session = Depends(get_db)):
    obj = Localizacao(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=LocalizacaoOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Localizacao).filter(Localizacao.id == id, Localizacao.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Localização não encontrada")
    return obj


@router.patch("/{id}", response_model=LocalizacaoOut)
def atualizar(id: int, payload: LocalizacaoUpdate, db: Session = Depends(get_db)):
    obj = db.query(Localizacao).filter(Localizacao.id == id, Localizacao.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Localização não encontrada")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    obj = db.query(Localizacao).filter(Localizacao.id == id, Localizacao.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Localização não encontrada")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()
