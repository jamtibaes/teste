from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from datetime import date

from app.database import get_db
from app.models.movimentacao import Movimentacao, TipoMovimentacaoEnum

router = APIRouter(prefix="/movimentacoes", tags=["movimentações"])


class MovimentacaoCreate:
    pass


@router.get("/", response_model=List[dict])
def listar(db: Session = Depends(get_db)):
    items = db.query(Movimentacao).order_by(Movimentacao.data.desc()).limit(200).all()
    return [
        {
            "id": m.id,
            "equipamento_id": m.equipamento_id,
            "tipo": m.tipo,
            "data": str(m.data),
            "localizacao_origem_id": m.localizacao_origem_id,
            "localizacao_destino_id": m.localizacao_destino_id,
            "cliente_id": m.cliente_id,
            "observacao": m.observacao,
        }
        for m in items
    ]


@router.post("/", status_code=201)
def criar(payload: dict, db: Session = Depends(get_db)):
    from app.models.equipamento import Equipamento
    equip = db.query(Equipamento).filter(Equipamento.id == payload.get("equipamento_id")).first()
    if not equip:
        raise HTTPException(404, "Equipamento não encontrado")

    mov = Movimentacao(
        equipamento_id=payload["equipamento_id"],
        tipo=payload.get("tipo", TipoMovimentacaoEnum.transferencia),
        localizacao_origem_id=equip.localizacao_id,
        localizacao_destino_id=payload.get("localizacao_destino_id"),
        cliente_id=payload.get("cliente_id"),
        contrato_id=payload.get("contrato_id"),
        data=payload.get("data", date.today()),
        usuario_id=payload.get("usuario_id"),
        observacao=payload.get("observacao"),
    )
    db.add(mov)

    if payload.get("localizacao_destino_id"):
        equip.localizacao_id = payload["localizacao_destino_id"]
    if payload.get("novo_status"):
        equip.status = payload["novo_status"]

    db.commit()
    db.refresh(mov)
    return {"id": mov.id, "equipamento_id": mov.equipamento_id, "tipo": mov.tipo, "data": str(mov.data)}
