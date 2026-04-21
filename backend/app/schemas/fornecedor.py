from pydantic import BaseModel
from typing import Optional
from app.models.fornecedor import TipoFornecedorEnum


class FornecedorBase(BaseModel):
    nome: str
    tipo: TipoFornecedorEnum


class FornecedorCreate(FornecedorBase):
    pass


class FornecedorUpdate(BaseModel):
    nome: Optional[str] = None
    tipo: Optional[TipoFornecedorEnum] = None


class FornecedorOut(FornecedorBase):
    id: int

    class Config:
        from_attributes = True
