from sqlalchemy import String, Boolean, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.base_mixin import TimestampMixin


class Acessorio(Base, TimestampMixin):
    __tablename__ = "acessorios"

    id: Mapped[int] = mapped_column(primary_key=True)
    part_number: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    descricao: Mapped[str] = mapped_column(String(500))
    fabricante_id: Mapped[int | None] = mapped_column(ForeignKey("fornecedores.id"), nullable=True)
    categoria_id: Mapped[int | None] = mapped_column(ForeignKey("categorias.id"), nullable=True)
    observacao: Mapped[str | None] = mapped_column(String(1000), nullable=True)

    fabricante = relationship("Fornecedor", back_populates="acessorios")
    categoria = relationship("Categoria", back_populates="acessorios")
    produtos_compativeis = relationship("ProdutoAcessorio", back_populates="acessorio")


class ProdutoAcessorio(Base):
    __tablename__ = "produto_acessorios"

    id: Mapped[int] = mapped_column(primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    acessorio_id: Mapped[int] = mapped_column(ForeignKey("acessorios.id"))
    obrigatorio: Mapped[bool] = mapped_column(Boolean, default=False)
    quantidade: Mapped[int] = mapped_column(Integer, default=1)

    produto = relationship("Produto", back_populates="acessorios_compativeis")
    acessorio = relationship("Acessorio", back_populates="produtos_compativeis")
