from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date, datetime, timezone

from app.database import get_db
from app.models.inventario import Inventario, InventarioItem, StatusInventarioEnum, StatusItemInventarioEnum
from app.models.equipamento import Equipamento

router = APIRouter(prefix="/inventarios", tags=["inventário"])


@router.get("/", response_model=List[dict])
def listar(db: Session = Depends(get_db)):
    items = db.query(Inventario).filter(Inventario.deleted_at == None).all()
    return [
        {
            "id": i.id,
            "localizacao_id": i.localizacao_id,
            "data_inicio": str(i.data_inicio),
            "data_fim": str(i.data_fim) if i.data_fim else None,
            "status": i.status,
            "total_itens": len(i.itens),
        }
        for i in items
    ]


@router.post("/", status_code=201)
def criar(payload: dict, db: Session = Depends(get_db)):
    inv = Inventario(
        localizacao_id=payload["localizacao_id"],
        data_inicio=payload.get("data_inicio", date.today()),
        responsavel_id=payload.get("responsavel_id"),
    )
    db.add(inv)
    db.commit()
    db.refresh(inv)
    return {"id": inv.id, "localizacao_id": inv.localizacao_id, "status": inv.status}


@router.get("/{id}")
def obter(id: int, db: Session = Depends(get_db)):
    inv = db.query(Inventario).filter(Inventario.id == id, Inventario.deleted_at == None).first()
    if not inv:
        raise HTTPException(404, "Inventário não encontrado")
    return {
        "id": inv.id,
        "localizacao_id": inv.localizacao_id,
        "data_inicio": str(inv.data_inicio),
        "data_fim": str(inv.data_fim) if inv.data_fim else None,
        "status": inv.status,
        "itens": [
            {
                "id": item.id,
                "equipamento_id": item.equipamento_id,
                "rfid_lido": item.rfid_lido,
                "status": item.status,
            }
            for item in inv.itens
        ],
    }


@router.post("/{id}/leitura-rfid")
def leitura_rfid(id: int, payload: dict, db: Session = Depends(get_db)):
    inv = db.query(Inventario).filter(Inventario.id == id).first()
    if not inv:
        raise HTTPException(404, "Inventário não encontrado")

    rfid = payload.get("rfid_tag")
    equip = db.query(Equipamento).filter(Equipamento.rfid_tag == rfid).first()

    item = InventarioItem(
        inventario_id=id,
        equipamento_id=equip.id if equip else None,
        rfid_lido=rfid,
        data_leitura=datetime.now(timezone.utc),
        status=StatusItemInventarioEnum.encontrado if equip else StatusItemInventarioEnum.extra,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return {"id": item.id, "equipamento_id": item.equipamento_id, "status": item.status}


@router.patch("/{id}/concluir")
def concluir(id: int, db: Session = Depends(get_db)):
    inv = db.query(Inventario).filter(Inventario.id == id).first()
    if not inv:
        raise HTTPException(404, "Inventário não encontrado")
    inv.status = StatusInventarioEnum.concluido
    inv.data_fim = date.today()
    db.commit()
    return {"status": "concluido"}
