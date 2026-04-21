from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timezone

from app.database import get_db
from app.models.recebimento import Recebimento, RecebimentoItem
from app.models.equipamento import Equipamento, StatusEquipamentoEnum, ProprietarioTipoEnum
from app.schemas.recebimento import RecebimentoCreate, RecebimentoOut

router = APIRouter(prefix="/recebimentos", tags=["recebimento"])


@router.get("/", response_model=List[RecebimentoOut])
def listar(db: Session = Depends(get_db)):
    return db.query(Recebimento).filter(Recebimento.deleted_at == None).order_by(Recebimento.data_recebimento.desc()).all()


@router.post("/", response_model=RecebimentoOut, status_code=201)
def criar(payload: RecebimentoCreate, db: Session = Depends(get_db)):
    itens = payload.itens or []
    data = payload.model_dump(exclude={"itens"})
    obj = Recebimento(**data)
    db.add(obj)
    db.flush()

    for item in itens:
        ri = RecebimentoItem(recebimento_id=obj.id, **item.model_dump())
        db.add(ri)
        db.flush()

        if item.status_checklist == "ok":
            equip = Equipamento(
                produto_id=item.produto_id,
                serial_number=item.serial_number,
                patrimonio=item.patrimonio,
                rfid_tag=item.rfid_tag,
                proprietario_tipo=ProprietarioTipoEnum.quebeck,
                status=StatusEquipamentoEnum.estoque,
                nf=payload.nota_fiscal,
                data_entrada=payload.data_recebimento,
            )
            db.add(equip)

    db.commit()
    db.refresh(obj)
    return obj


@router.get("/{id}", response_model=RecebimentoOut)
def obter(id: int, db: Session = Depends(get_db)):
    obj = db.query(Recebimento).filter(Recebimento.id == id, Recebimento.deleted_at == None).first()
    if not obj:
        raise HTTPException(404, "Recebimento não encontrado")
    return obj
