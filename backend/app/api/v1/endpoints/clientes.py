from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone

from app.database import get_db
from app.models.cliente import Cliente, ClienteContato
from app.schemas.cliente import ClienteCreate, ClienteUpdate, ClienteOut, ClienteContatoCreate, ClienteContatoOut

router = APIRouter(prefix="/clientes", tags=["clientes"])


@router.get("/", response_model=List[ClienteOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Cliente).filter(Cliente.deleted_at == None).all()


@router.post("/", response_model=ClienteOut, status_code=201)
def criar(payload: ClienteCreate, db: Session = Depends(get_db)):
    contatos = payload.contatos or []
    data = payload.model_dump(exclude={"contatos"})
    obj = Cliente(**data)
    db.add(obj)
    db.flush()
    for c in contatos:
        db.add(ClienteContato(cliente_id=obj.id, **c.model_dump()))
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=ClienteOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Cliente).filter(Cliente.id == id, Cliente.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Cliente não encontrado")
    return obj


@router.patch("/{id}", response_model=ClienteOut)
def atualizar(id: int, payload: ClienteUpdate, db: Session = Depends(get_db)):
    obj = db.query(Cliente).filter(Cliente.id == id, Cliente.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Cliente não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/{id}", status_code=204)
def deletar(id: int, db: Session = Depends(get_db)):
    obj = db.query(Cliente).filter(Cliente.id == id, Cliente.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Cliente não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()


@router.post("/{id}/contatos", response_model=ClienteContatoOut, status_code=201)
def adicionar_contato(id: int, payload: ClienteContatoCreate, db: Session = Depends(get_db)):
    cliente = db.query(Cliente).filter(Cliente.id == id, Cliente.deleted_at == None).first()
    if not cliente:
        raise HTTPException(404, "Cliente não encontrado")
    contato = ClienteContato(cliente_id=id, **payload.model_dump())
    db.add(contato)
    db.commit()
    db.refresh(contato)
    return contato


@router.delete("/{id}/contatos/{contato_id}", status_code=204)
def remover_contato(id: int, contato_id: int, db: Session = Depends(get_db)):
    contato = db.query(ClienteContato).filter(ClienteContato.id == contato_id, ClienteContato.cliente_id == id).first()
    if not contato:
        raise HTTPException(404, "Contato não encontrado")
    db.delete(contato)
    db.commit()
