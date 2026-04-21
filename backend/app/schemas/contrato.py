from pydantic import BaseModel
from typing import Optional, List
from datetime import date
from app.models.contrato import StatusContratoEnum, TipoContratoServicoEnum


class ContratoEquipamentoBase(BaseModel):
    cliente_id: int
    numero_contrato: str
    data_inicio: Optional[date] = None
    data_fim: Optional[date] = None
    status: StatusContratoEnum = StatusContratoEnum.ativo
    valor_mensal: Optional[float] = None
    observacao: Optional[str] = None


class ContratoEquipamentoCreate(ContratoEquipamentoBase):
    pass


class ContratoEquipamentoUpdate(BaseModel):
    numero_contrato: Optional[str] = None
    data_inicio: Optional[date] = None
    data_fim: Optional[date] = None
    status: Optional[StatusContratoEnum] = None
    valor_mensal: Optional[float] = None
    observacao: Optional[str] = None


class ContratoEquipamentoOut(ContratoEquipamentoBase):
    id: int

    class Config:
        from_attributes = True


class ContratoServicoBase(BaseModel):
    fornecedor_id: int
    numero_contrato: str
    data_inicio: Optional[date] = None
    data_fim: Optional[date] = None
    status: StatusContratoEnum = StatusContratoEnum.ativo
    tipo: TipoContratoServicoEnum = TipoContratoServicoEnum.manutencao
    observacao: Optional[str] = None


class ContratoServicoCreate(ContratoServicoBase):
    pass


class ContratoServicoUpdate(BaseModel):
    numero_contrato: Optional[str] = None
    data_inicio: Optional[date] = None
    data_fim: Optional[date] = None
    status: Optional[StatusContratoEnum] = None
    tipo: Optional[TipoContratoServicoEnum] = None
    observacao: Optional[str] = None


class ContratoServicoOut(ContratoServicoBase):
    id: int

    class Config:
        from_attributes = True
