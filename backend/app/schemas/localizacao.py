from pydantic import BaseModel
from typing import Optional, List
from app.models.localizacao import TipoLocalizacaoEnum


class LocalizacaoBase(BaseModel):
    nome: str
    tipo: TipoLocalizacaoEnum
    localizacao_pai_id: Optional[int] = None


class LocalizacaoCreate(LocalizacaoBase):
    pass


class LocalizacaoUpdate(BaseModel):
    nome: Optional[str] = None
    tipo: Optional[TipoLocalizacaoEnum] = None
    localizacao_pai_id: Optional[int] = None


class LocalizacaoOut(LocalizacaoBase):
    id: int
    filhos: List["LocalizacaoOut"] = []

    class Config:
        from_attributes = True


LocalizacaoOut.model_rebuild()
