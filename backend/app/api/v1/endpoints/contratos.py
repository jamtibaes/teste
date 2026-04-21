from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone

from app.database import get_db
from app.models.contrato import ContratoEquipamento, ContratoEquipamentoItem, ContratoServico
from app.schemas.contrato import (
    ContratoEquipamentoCreate, ContratoEquipamentoUpdate, ContratoEquipamentoOut,
    ContratoServicoCreate, ContratoServicoUpdate, ContratoServicoOut,
)

router = APIRouter(prefix="/contratos", tags=["contratos"])


@router.get("/equipamento", response_model=List[ContratoEquipamentoOut])
def listar_equip(db: Session = Depends(get_db)):
    return db.query(ContratoEquipamento).filter(ContratoEquipamento.deleted_at == None).all()


@router.post("/equipamento", response_model=ContratoEquipamentoOut, status_code=201)
def criar_equip(payload: ContratoEquipamentoCreate, db: Session = Depends(get_db)):
    obj = ContratoEquipamento(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/equipamento/{id}", response_model=ContratoEquipamentoOut)
def obter_equip(id: int, db: Session = Depends(get_db)):
    obj = db.query(ContratoEquipamento).filter(ContratoEquipamento.id == id, ContratoEquipamento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Contrato não encontrado")
    return obj


@router.patch("/equipamento/{id}", response_model=ContratoEquipamentoOut)
def atualizar_equip(id: int, payload: ContratoEquipamentoUpdate, db: Session = Depends(get_db)):
    obj = db.query(ContratoEquipamento).filter(ContratoEquipamento.id == id, ContratoEquipamento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Contrato não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/equipamento/{id}", status_code=204)
def deletar_equip(id: int, db: Session = Depends(get_db)):
    obj = db.query(ContratoEquipamento).filter(ContratoEquipamento.id == id, ContratoEquipamento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Contrato não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()


@router.post("/equipamento/{id}/equipamentos/{equipamento_id}", status_code=201)
def vincular_equipamento(id: int, equipamento_id: int, db: Session = Depends(get_db)):
    item = ContratoEquipamentoItem(contrato_id=id, equipamento_id=equipamento_id)
    db.add(item)
    db.commit()
    return {"ok": True}


@router.get("/servico", response_model=List[ContratoServicoOut])
def listar_servico(db: Session = Depends(get_db)):
    return db.query(ContratoServico).filter(ContratoServico.deleted_at == None).all()


@router.post("/servico", response_model=ContratoServicoOut, status_code=201)
def criar_servico(payload: ContratoServicoCreate, db: Session = Depends(get_db)):
    obj = ContratoServico(**payload.model_dump())
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj


@router.get("/servico/{id}", response_model=ContratoServicoOut)
def obter_servico(id: int, db: Session = Depends(get_db)):
    obj = db.query(ContratoServico).filter(ContratoServico.id == id, ContratoServico.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Contrato não encontrado")
    return obj


@router.patch("/servico/{id}", response_model=ContratoServicoOut)
def atualizar_servico(id: int, payload: ContratoServicoUpdate, db: Session = Depends(get_db)):
    obj = db.query(ContratoServico).filter(ContratoServico.id == id, ContratoServico.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Contrato não encontrado")
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj


@router.delete("/servico/{id}", status_code=204)
def deletar_servico(id: int, db: Session = Depends(get_db)):
    obj = db.query(ContratoServico).filter(ContratoServico.id == id, ContratoServico.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Contrato não encontrado")
    obj.deleted_at = datetime.now(timezone.utc)
    db.commit()
