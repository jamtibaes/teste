from sqlalchemy import String, Boolean, ForeignKey, Enum, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class TipoProdutoEnum(str, enum.Enum):
    coletor = "coletor"
    leitor_codigo_barras = "leitor_codigo_barras"
    impressora_termica = "impressora_termica"
    access_point = "access_point"
    acessorio = "acessorio"
    outro = "outro"


class Categoria(Base, TimestampMixin):
    __tablename__ = "categorias"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(100), unique=True)
    descricao: Mapped[str | None] = mapped_column(String(500), nullable=True)

    produtos = relationship("Produto", back_populates="categoria")
    acessorios = relationship("Acessorio", back_populates="categoria")


class Produto(Base, TimestampMixin):
    __tablename__ = "produtos"

    id: Mapped[int] = mapped_column(primary_key=True)
    part_number: Mapped[str] = mapped_column(String(100), unique=True, index=True)
    descricao: Mapped[str] = mapped_column(String(500))
    fabricante_id: Mapped[int | None] = mapped_column(ForeignKey("fornecedores.id"), nullable=True)
    categoria_id: Mapped[int | None] = mapped_column(ForeignKey("categorias.id"), nullable=True)
    tipo_produto: Mapped[TipoProdutoEnum] = mapped_column(Enum(TipoProdutoEnum), default=TipoProdutoEnum.outro)
    controla_serial: Mapped[bool] = mapped_column(Boolean, default=True)
    controla_rfid: Mapped[bool] = mapped_column(Boolean, default=False)
    imagem_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    datasheet_url: Mapped[str | None] = mapped_column(String(500), nullable=True)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    fabricante = relationship("Fornecedor", back_populates="produtos", foreign_keys=[fabricante_id])
    categoria = relationship("Categoria", back_populates="produtos")
    atributos = relationship("ProdutoAtributo", back_populates="produto", cascade="all, delete-orphan")
    acessorios_compativeis = relationship("ProdutoAcessorio", back_populates="produto", cascade="all, delete-orphan")
    equipamentos = relationship("Equipamento", back_populates="produto")


class ProdutoAtributo(Base):
    __tablename__ = "produto_atributos"

    id: Mapped[int] = mapped_column(primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    chave: Mapped[str] = mapped_column(String(100))
    valor: Mapped[str] = mapped_column(String(500))

    produto = relationship("Produto", back_populates="atributos")
