from sqlalchemy import String, ForeignKey, Enum, Date, Numeric, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class StatusContratoEnum(str, enum.Enum):
    ativo = "ativo"
    encerrado = "encerrado"
    suspenso = "suspenso"
    a_vencer = "a_vencer"


class ContratoEquipamento(Base, TimestampMixin):
    __tablename__ = "contratos_equipamento"

    id: Mapped[int] = mapped_column(primary_key=True)
    cliente_id: Mapped[int] = mapped_column(ForeignKey("clientes.id"))
    numero_contrato: Mapped[str] = mapped_column(String(100), index=True)
    data_inicio: Mapped[str | None] = mapped_column(Date, nullable=True)
    data_fim: Mapped[str | None] = mapped_column(Date, nullable=True)
    status: Mapped[StatusContratoEnum] = mapped_column(Enum(StatusContratoEnum), default=StatusContratoEnum.ativo)
    valor_mensal: Mapped[float | None] = mapped_column(Numeric(12, 2), nullable=True)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    cliente = relationship("Cliente", back_populates="contratos_equipamento")
    itens = relationship("ContratoEquipamentoItem", back_populates="contrato", cascade="all, delete-orphan")


class ContratoEquipamentoItem(Base):
    __tablename__ = "contrato_equipamento_itens"

    id: Mapped[int] = mapped_column(primary_key=True)
    contrato_id: Mapped[int] = mapped_column(ForeignKey("contratos_equipamento.id"))
    equipamento_id: Mapped[int] = mapped_column(ForeignKey("equipamentos.id"))

    contrato = relationship("ContratoEquipamento", back_populates="itens")
    equipamento = relationship("Equipamento", foreign_keys=[equipamento_id])


class TipoContratoServicoEnum(str, enum.Enum):
    manutencao = "manutencao"
    suporte = "suporte"
    garantia_estendida = "garantia_estendida"


class ContratoServico(Base, TimestampMixin):
    __tablename__ = "contratos_servico"

    id: Mapped[int] = mapped_column(primary_key=True)
    fornecedor_id: Mapped[int] = mapped_column(ForeignKey("fornecedores.id"))
    numero_contrato: Mapped[str] = mapped_column(String(100), index=True)
    data_inicio: Mapped[str | None] = mapped_column(Date, nullable=True)
    data_fim: Mapped[str | None] = mapped_column(Date, nullable=True)
    status: Mapped[StatusContratoEnum] = mapped_column(Enum(StatusContratoEnum), default=StatusContratoEnum.ativo)
    tipo: Mapped[TipoContratoServicoEnum] = mapped_column(Enum(TipoContratoServicoEnum), default=TipoContratoServicoEnum.manutencao)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    fornecedor = relationship("Fornecedor", back_populates="contratos_servico")
