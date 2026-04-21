from sqlalchemy import String, ForeignKey, Enum, Date, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class TipoRecebimentoEnum(str, enum.Enum):
    compra_empresa = "compra_empresa"
    entrada_distribuidor = "entrada_distribuidor"
    retorno_cliente = "retorno_cliente"
    homologacao = "homologacao"


class StatusChecklistEnum(str, enum.Enum):
    ok = "ok"
    danificado = "danificado"
    faltando = "faltando"


class Recebimento(Base, TimestampMixin):
    __tablename__ = "recebimentos"

    id: Mapped[int] = mapped_column(primary_key=True)
    fornecedor_id: Mapped[int | None] = mapped_column(ForeignKey("fornecedores.id"), nullable=True)
    data_recebimento: Mapped[str] = mapped_column(Date)
    nota_fiscal: Mapped[str | None] = mapped_column(String(100), nullable=True)
    tipo: Mapped[TipoRecebimentoEnum] = mapped_column(Enum(TipoRecebimentoEnum))
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    fornecedor = relationship("Fornecedor", back_populates="recebimentos")
    itens = relationship("RecebimentoItem", back_populates="recebimento", cascade="all, delete-orphan")


class RecebimentoItem(Base, TimestampMixin):
    __tablename__ = "recebimento_itens"

    id: Mapped[int] = mapped_column(primary_key=True)
    recebimento_id: Mapped[int] = mapped_column(ForeignKey("recebimentos.id"))
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    serial_number: Mapped[str | None] = mapped_column(String(100), nullable=True)
    patrimonio: Mapped[str | None] = mapped_column(String(50), nullable=True)
    rfid_tag: Mapped[str | None] = mapped_column(String(100), nullable=True)
    status_checklist: Mapped[StatusChecklistEnum] = mapped_column(Enum(StatusChecklistEnum), default=StatusChecklistEnum.ok)
    observacao_checklist: Mapped[str | None] = mapped_column(Text, nullable=True)

    recebimento = relationship("Recebimento", back_populates="itens")
    produto = relationship("Produto")
