from pydantic import BaseModel
from typing import Optional, List
from datetime import date
from app.models.reserva import TipoReservaEnum, StatusReservaEnum


class ReservaItemBase(BaseModel):
    produto_id: int
    equipamento_id_especifico: Optional[int] = None
    quantidade: int = 1
    observacao: Optional[str] = None


class ReservaItemCreate(ReservaItemBase):
    pass


class ReservaItemOut(ReservaItemBase):
    id: int

    class Config:
        from_attributes = True


class ReservaBase(BaseModel):
    tipo: TipoReservaEnum
    cliente_id: Optional[int] = None
    data_reserva: date
    data_retorno_prevista: Optional[date] = None
    status: StatusReservaEnum = StatusReservaEnum.aberta
    observacao: Optional[str] = None


class ReservaCreate(ReservaBase):
    itens: List[ReservaItemCreate] = []


class ReservaUpdate(BaseModel):
    tipo: Optional[TipoReservaEnum] = None
    cliente_id: Optional[int] = None
    data_retorno_prevista: Optional[date] = None
    status: Optional[StatusReservaEnum] = None
    observacao: Optional[str] = None


class ReservaOut(ReservaBase):
    id: int
    itens: List[ReservaItemOut] = []

    class Config:
        from_attributes = True
