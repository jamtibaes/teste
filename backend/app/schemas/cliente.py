from pydantic import BaseModel
from typing import Optional, List


class ClienteContatoBase(BaseModel):
    nome: str
    telefone: Optional[str] = None
    whatsapp: Optional[str] = None


class ClienteContatoCreate(ClienteContatoBase):
    pass


class ClienteContatoOut(ClienteContatoBase):
    id: int

    class Config:
        from_attributes = True


class ClienteBase(BaseModel):
    nome: str
    cnpj: Optional[str] = None
    logradouro: Optional[str] = None
    complemento: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None
    observacao: Optional[str] = None


class ClienteCreate(ClienteBase):
    contatos: Optional[List[ClienteContatoCreate]] = []


class ClienteUpdate(BaseModel):
    nome: Optional[str] = None
    cnpj: Optional[str] = None
    logradouro: Optional[str] = None
    complemento: Optional[str] = None
    bairro: Optional[str] = None
    cidade: Optional[str] = None
    estado: Optional[str] = None
    cep: Optional[str] = None
    observacao: Optional[str] = None


class ClienteOut(ClienteBase):
    id: int
    contatos: List[ClienteContatoOut] = []

    class Config:
        from_attributes = True
