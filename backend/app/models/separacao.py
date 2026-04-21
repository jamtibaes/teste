from sqlalchemy import String, ForeignKey, Enum, Date, Integer, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class StatusSeparacaoEnum(str, enum.Enum):
    em_separacao = "em_separacao"
    concluida = "concluida"
    cancelada = "cancelada"


class Separacao(Base, TimestampMixin):
    __tablename__ = "separacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    reserva_id: Mapped[int] = mapped_column(ForeignKey("reservas.id"), unique=True)
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    data_separacao: Mapped[str | None] = mapped_column(Date, nullable=True)
    status: Mapped[StatusSeparacaoEnum] = mapped_column(Enum(StatusSeparacaoEnum), default=StatusSeparacaoEnum.em_separacao)
    observacao_ia: Mapped[str | None] = mapped_column(Text, nullable=True)

    reserva = relationship("Reserva", back_populates="separacao")
    itens = relationship("SeparacaoItem", back_populates="separacao", cascade="all, delete-orphan")


class SeparacaoItem(Base):
    __tablename__ = "separacao_itens"

    id: Mapped[int] = mapped_column(primary_key=True)
    separacao_id: Mapped[int] = mapped_column(ForeignKey("separacoes.id"))
    equipamento_id: Mapped[int | None] = mapped_column(ForeignKey("equipamentos.id"), nullable=True)
    acessorio_id: Mapped[int | None] = mapped_column(ForeignKey("acessorios.id"), nullable=True)
    quantidade: Mapped[int] = mapped_column(Integer, default=1)

    separacao = relationship("Separacao", back_populates="itens")
    equipamento = relationship("Equipamento", back_populates="itens_separacao")
    acessorio = relationship("Acessorio", foreign_keys=[acessorio_id])
