from pydantic import BaseModel
from typing import Optional, List
from app.models.produto import TipoProdutoEnum


class CategoriaBase(BaseModel):
    nome: str
    descricao: Optional[str] = None


class CategoriaCreate(CategoriaBase):
    pass


class CategoriaOut(CategoriaBase):
    id: int

    class Config:
        from_attributes = True


class ProdutoAtributoBase(BaseModel):
    chave: str
    valor: str


class ProdutoAtributoCreate(ProdutoAtributoBase):
    pass


class ProdutoAtributoOut(ProdutoAtributoBase):
    id: int

    class Config:
        from_attributes = True


class ProdutoBase(BaseModel):
    part_number: str
    descricao: str
    fabricante_id: Optional[int] = None
    categoria_id: Optional[int] = None
    tipo_produto: TipoProdutoEnum = TipoProdutoEnum.outro
    controla_serial: bool = True
    controla_rfid: bool = False
    imagem_url: Optional[str] = None
    datasheet_url: Optional[str] = None
    observacao: Optional[str] = None


class ProdutoCreate(ProdutoBase):
    atributos: Optional[List[ProdutoAtributoCreate]] = []


class ProdutoUpdate(BaseModel):
    descricao: Optional[str] = None
    fabricante_id: Optional[int] = None
    categoria_id: Optional[int] = None
    tipo_produto: Optional[TipoProdutoEnum] = None
    controla_serial: Optional[bool] = None
    controla_rfid: Optional[bool] = None
    imagem_url: Optional[str] = None
    datasheet_url: Optional[str] = None
    observacao: Optional[str] = None


class ProdutoOut(ProdutoBase):
    id: int
    atributos: List[ProdutoAtributoOut] = []
    fabricante: Optional[dict] = None
    categoria: Optional[CategoriaOut] = None

    class Config:
        from_attributes = True
