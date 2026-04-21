from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class TipoFornecedorEnum(str, enum.Enum):
    fabricante = "fabricante"
    distribuidor = "distribuidor"


class Fornecedor(Base, TimestampMixin):
    __tablename__ = "fornecedores"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(200), index=True)
    tipo: Mapped[TipoFornecedorEnum] = mapped_column(Enum(TipoFornecedorEnum))

    produtos = relationship("Produto", back_populates="fabricante", foreign_keys="Produto.fabricante_id")
    acessorios = relationship("Acessorio", back_populates="fabricante")
    recebimentos = relationship("Recebimento", back_populates="fornecedor")
    contratos_servico = relationship("ContratoServico", back_populates="fornecedor")
