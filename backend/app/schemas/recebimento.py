from pydantic import BaseModel
from typing import Optional, List
from datetime import date
from app.models.recebimento import TipoRecebimentoEnum, StatusChecklistEnum


class RecebimentoItemBase(BaseModel):
    produto_id: int
    serial_number: Optional[str] = None
    patrimonio: Optional[str] = None
    rfid_tag: Optional[str] = None
    status_checklist: StatusChecklistEnum = StatusChecklistEnum.ok
    observacao_checklist: Optional[str] = None


class RecebimentoItemCreate(RecebimentoItemBase):
    pass


class RecebimentoItemOut(RecebimentoItemBase):
    id: int

    class Config:
        from_attributes = True


class RecebimentoBase(BaseModel):
    fornecedor_id: Optional[int] = None
    data_recebimento: date
    nota_fiscal: Optional[str] = None
    tipo: TipoRecebimentoEnum
    observacao: Optional[str] = None


class RecebimentoCreate(RecebimentoBase):
    itens: List[RecebimentoItemCreate] = []


class RecebimentoOut(RecebimentoBase):
    id: int
    itens: List[RecebimentoItemOut] = []

    class Config:
        from_attributes = True
