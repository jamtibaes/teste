from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base
from app.models.base_mixin import TimestampMixin


class Cliente(Base, TimestampMixin):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(200), index=True)
    cnpj: Mapped[str | None] = mapped_column(String(20), nullable=True)
    logradouro: Mapped[str | None] = mapped_column(String(250), nullable=True)
    complemento: Mapped[str | None] = mapped_column(String(100), nullable=True)
    bairro: Mapped[str | None] = mapped_column(String(100), nullable=True)
    cidade: Mapped[str | None] = mapped_column(String(100), nullable=True)
    estado: Mapped[str | None] = mapped_column(String(2), nullable=True)
    cep: Mapped[str | None] = mapped_column(String(10), nullable=True)
    observacao: Mapped[str | None] = mapped_column(String(1000), nullable=True)

    contatos = relationship("ClienteContato", back_populates="cliente", cascade="all, delete-orphan")
    equipamentos = relationship("Equipamento", back_populates="cliente")
    reservas = relationship("Reserva", back_populates="cliente")
    contratos_equipamento = relationship("ContratoEquipamento", back_populates="cliente")


class ClienteContato(Base, TimestampMixin):
    __tablename__ = "cliente_contatos"

    id: Mapped[int] = mapped_column(primary_key=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"))
    nome: Mapped[str] = mapped_column(String(150))
    telefone: Mapped[str | None] = mapped_column(String(20), nullable=True)
    whatsapp: Mapped[str | None] = mapped_column(String(20), nullable=True)

    cliente = relationship("Cliente", back_populates="contatos")
