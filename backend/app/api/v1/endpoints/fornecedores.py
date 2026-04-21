from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.models.fornecedor import Fornecedor
from app.schemas.fornecedor import FornecedorCreate, FornecedorUpdate, FornecedorOut

router = APIRouter(prefix="/fornecedores", tags=["fornecedores"])


@router.get("/", response_model=List[FornecedorOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Fornecedor).filter(Fornecedor.deleted_at == None).all()


@router.post("/", response_model=FornecedorOut, status_code=201)
def criar(payload: FornecedorCreate, db: Session = Depends(get_db)):
    obj = Fornecedor(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=FornecedorOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Fornecedor).filter(Fornecedor.id == id, Fornecedor.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Fornecedor não encontrado")
    return obj


@router.patch("/{id}", response_model=FornecedorOut)
def atualizar(id: int, payload: FornecedorUpdate, db: Session = Depends(get_db)):
    obj = db.query(Fornecedor).filter(Fornecedor.id == id, Fornecedor.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Fornecedor não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    from datetime import datetime, timezone
    obj = db.query(Fornecedor).filter(Fornecedor.id == id, Fornecedor.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Fornecedor não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()
