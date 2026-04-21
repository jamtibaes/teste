from pydantic import BaseModel
from typing import Optional


class AcessorioBase(BaseModel):
    part_number: str
    descricao: str
    fabricante_id: Optional[int] = None
    categoria_id: Optional[int] = None
    observacao: Optional[str] = None


class AcessorioCreate(AcessorioBase):
    pass


class AcessorioUpdate(BaseModel):
    descricao: Optional[str] = None
    fabricante_id: Optional[int] = None
    categoria_id: Optional[int] = None
    observacao: Optional[str] = None


class AcessorioOut(AcessorioBase):
    id: int

    class Config:
        from_attributes = True


class ProdutoAcessorioCreate(BaseModel):
    acessorio_id: int
    obrigatorio: bool = False
    quantidade: int = 1


class ProdutoAcessorioOut(BaseModel):
    id: int
    produto_id: int
    acessorio_id: int
    obrigatorio: bool
    quantidade: int
    acessorio: AcessorioOut

    class Config:
        from_attributes = True
