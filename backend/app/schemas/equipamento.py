from pydantic import BaseModel
from typing import Optional
from datetime import date
from app.models.equipamento import ProprietarioTipoEnum, StatusEquipamentoEnum


class EquipamentoBase(BaseModel):
    produto_id: int
    serial_number: Optional[str] = None
    patrimonio: Optional[str] = None
    rfid_tag: Optional[str] = None
    proprietario_tipo: ProprietarioTipoEnum = ProprietarioTipoEnum.quebeck
    cliente_id: Optional[int] = None
    fornecedor_id: Optional[int] = None
    status: StatusEquipamentoEnum = StatusEquipamentoEnum.estoque
    localizacao_id: Optional[int] = None
    contrato_id: Optional[int] = None
    nf: Optional[str] = None
    data_entrada: Optional[date] = None
    apenas_demonstracao: bool = False
    observacao: Optional[str] = None


class EquipamentoCreate(EquipamentoBase):
    pass


class EquipamentoUpdate(BaseModel):
    serial_number: Optional[str] = None
    patrimonio: Optional[str] = None
    rfid_tag: Optional[str] = None
    proprietario_tipo: Optional[ProprietarioTipoEnum] = None
    cliente_id: Optional[int] = None
    fornecedor_id: Optional[int] = None
    status: Optional[StatusEquipamentoEnum] = None
    localizacao_id: Optional[int] = None
    contrato_id: Optional[int] = None
    nf: Optional[str] = None
    data_entrada: Optional[date] = None
    apenas_demonstracao: Optional[bool] = None
    observacao: Optional[str] = None


class EquipamentoOut(EquipamentoBase):
    id: int
    produto: Optional[dict] = None

    class Config:
        from_attributes = True
