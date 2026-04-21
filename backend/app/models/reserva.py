from sqlalchemy import String, ForeignKey, Enum, Date, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class TipoReservaEnum(str, enum.Enum):
    demonstracao = "demonstracao"
    contrato = "contrato"
    locacao = "locacao"


class StatusReservaEnum(str, enum.Enum):
    aberta = "aberta"
    separando = "separando"
    separado = "separado"
    enviado = "enviado"
    cancelado = "cancelado"


class Reserva(Base, TimestampMixin):
    __tablename__ = "reservas"

    id: Mapped[int] = mapped_column(primary_key=True)
    tipo: Mapped[TipoReservaEnum] = mapped_column(Enum(TipoReservaEnum))
    cliente_id: Mapped[int | None] = mapped_column(ForeignKey("clientes.id"), nullable=True)
    data_reserva: Mapped[str] = mapped_column(Date)
    data_retorno_prevista: Mapped[str | None] = mapped_column(Date, nullable=True)
    usuario_solicitante_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    status: Mapped[StatusReservaEnum] = mapped_column(Enum(StatusReservaEnum), default=StatusReservaEnum.aberta)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    cliente = relationship("Cliente", back_populates="reservas")
    itens = relationship("ReservaItem", back_populates="reserva", cascade="all, delete-orphan")
    separacao = relationship("Separacao", back_populates="reserva", uselist=False)


class ReservaItem(Base):
    __tablename__ = "reserva_itens"

    id: Mapped[int] = mapped_column(primary_key=True)
    reserva_id: Mapped[int] = mapped_column(ForeignKey("reservas.id"))
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    equipamento_id_especifico: Mapped[int | None] = mapped_column(ForeignKey("equipamentos.id"), nullable=True)
    quantidade: Mapped[int] = mapped_column(Integer, default=1)
    observacao: Mapped[str | None] = mapped_column(String(500), nullable=True)

    reserva = relationship("Reserva", back_populates="itens")
    produto = relationship("Produto")
    equipamento_especifico = relationship("Equipamento", foreign_keys=[equipamento_id_especifico])
