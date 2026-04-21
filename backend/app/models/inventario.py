from sqlalchemy import String, ForeignKey, Enum, Date, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class StatusInventarioEnum(str, enum.Enum):
    em_andamento = "em_andamento"
    concluido = "concluido"
    cancelado = "cancelado"


class StatusItemInventarioEnum(str, enum.Enum):
    encontrado = "encontrado"
    nao_encontrado = "nao_encontrado"
    extra = "extra"


class Inventario(Base, TimestampMixin):
    __tablename__ = "inventarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    localizacao_id: Mapped[int] = mapped_column(ForeignKey("localizacoes.id"))
    data_inicio: Mapped[str] = mapped_column(Date)
    data_fim: Mapped[str | None] = mapped_column(Date, nullable=True)
    responsavel_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    status: Mapped[StatusInventarioEnum] = mapped_column(Enum(StatusInventarioEnum), default=StatusInventarioEnum.em_andamento)

    localizacao = relationship("Localizacao", back_populates="inventarios")
    itens = relationship("InventarioItem", back_populates="inventario", cascade="all, delete-orphan")


class InventarioItem(Base, TimestampMixin):
    __tablename__ = "inventario_itens"

    id: Mapped[int] = mapped_column(primary_key=True)
    inventario_id: Mapped[int] = mapped_column(ForeignKey("inventarios.id"))
    equipamento_id: Mapped[int | None] = mapped_column(ForeignKey("equipamentos.id"), nullable=True)
    rfid_lido: Mapped[str | None] = mapped_column(String(100), nullable=True)
    data_leitura: Mapped[str | None] = mapped_column(DateTime(timezone=True), nullable=True)
    status: Mapped[StatusItemInventarioEnum] = mapped_column(Enum(StatusItemInventarioEnum), default=StatusItemInventarioEnum.encontrado)

    inventario = relationship("Inventario", back_populates="itens")
    equipamento = relationship("Equipamento", back_populates="itens_inventario")
