from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from datetime import date, timedelta

from app.database import get_db
from app.models.equipamento import Equipamento, StatusEquipamentoEnum
from app.models.reserva import Reserva, StatusReservaEnum, TipoReservaEnum
from app.models.contrato import ContratoEquipamento, StatusContratoEnum

router = APIRouter(prefix="/dashboard", tags=["dashboard"])


@router.get("/summary")
def get_summary(db: Session = Depends(get_db)):
    hoje = date.today()
    em_30_dias = hoje + timedelta(days=30)

    def count_status(status):
        return db.query(func.count(Equipamento.id)).filter(
            Equipamento.status == status, Equipamento.deleted_at == None
        ).scalar() or 0

    total = db.query(func.count(Equipamento.id)).filter(Equipamento.deleted_at == None).scalar() or 0
    reservados = count_status(StatusEquipamentoEnum.reservado)
    em_contrato = count_status(StatusEquipamentoEnum.contrato)
    em_locacao = count_status(StatusEquipamentoEnum.locacao)
    backup = count_status(StatusEquipamentoEnum.backup)
    disponivel = count_status(StatusEquipamentoEnum.estoque)
    manutencao = count_status(StatusEquipamentoEnum.manutencao)

    demo_total = db.query(func.count(Equipamento.id)).filter(
        Equipamento.status == StatusEquipamentoEnum.demonstracao,
        Equipamento.deleted_at == None,
    ).scalar() or 0

    demo_atrasado = db.query(func.count(Reserva.id)).filter(
        Reserva.tipo == TipoReservaEnum.demonstracao,
        Reserva.status == StatusReservaEnum.enviado,
        Reserva.data_retorno_prevista < hoje,
        Reserva.deleted_at == None,
    ).scalar() or 0

    fornecedor_count = db.query(func.count(Equipamento.id)).filter(
        Equipamento.proprietario_tipo == "fornecedor",
        Equipamento.deleted_at == None,
    ).scalar() or 0

    contratos_ativos = db.query(func.count(ContratoEquipamento.id)).filter(
        ContratoEquipamento.status == StatusContratoEnum.ativo,
        ContratoEquipamento.deleted_at == None,
    ).scalar() or 0

    contratos_a_vencer = db.query(func.count(ContratoEquipamento.id)).filter(
        ContratoEquipamento.status == StatusContratoEnum.ativo,
        ContratoEquipamento.data_fim <= em_30_dias,
        ContratoEquipamento.data_fim >= hoje,
        ContratoEquipamento.deleted_at == None,
    ).scalar() or 0

    return {
        "total": total,
        "reservados": reservados,
        "em_contrato": em_contrato,
        "em_locacao": em_locacao,
        "backup": backup,
        "disponivel": disponivel,
        "manutencao": manutencao,
        "demonstracao": {
            "total": demo_total,
            "atrasado": demo_atrasado,
        },
        "fornecedor": fornecedor_count,
        "contratos": {
            "ativos": contratos_ativos,
            "a_vencer": contratos_a_vencer,
            "total": contratos_ativos + contratos_a_vencer,
        },
    }
