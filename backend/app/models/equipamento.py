from sqlalchemy import String, Boolean, ForeignKey, Enum, Date, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class ProprietarioTipoEnum(str, enum.Enum):
    quebeck = "quebeck"
    cliente = "cliente"
    fornecedor = "fornecedor"


class StatusEquipamentoEnum(str, enum.Enum):
    estoque = "estoque"
    demonstracao = "demonstracao"
    contrato = "contrato"
    locacao = "locacao"
    manutencao = "manutencao"
    reservado = "reservado"
    backup = "backup"
    baixado = "baixado"


class Equipamento(Base, TimestampMixin):
    __tablename__ = "equipamentos"

    id: Mapped[int] = mapped_column(primary_key=True)
    produto_id: Mapped[int] = mapped_column(ForeignKey("produtos.id"))
    serial_number: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    patrimonio: Mapped[str | None] = mapped_column(String(50), nullable=True, index=True)
    rfid_tag: Mapped[str | None] = mapped_column(String(100), nullable=True, index=True)
    proprietario_tipo: Mapped[ProprietarioTipoEnum] = mapped_column(Enum(ProprietarioTipoEnum), default=ProprietarioTipoEnum.quebeck)
    cliente_id: Mapped[int | None] = mapped_column(ForeignKey("clientes.id"), nullable=True)
    fornecedor_id: Mapped[int | None] = mapped_column(ForeignKey("fornecedores.id"), nullable=True)
    status: Mapped[StatusEquipamentoEnum] = mapped_column(Enum(StatusEquipamentoEnum), default=StatusEquipamentoEnum.estoque)
    localizacao_id: Mapped[int | None] = mapped_column(ForeignKey("localizacoes.id"), nullable=True)
    contrato_id: Mapped[int | None] = mapped_column(ForeignKey("contratos_equipamento.id"), nullable=True)
    nf: Mapped[str | None] = mapped_column(String(100), nullable=True)
    data_entrada: Mapped[str | None] = mapped_column(Date, nullable=True)
    apenas_demonstracao: Mapped[bool] = mapped_column(Boolean, default=False)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    produto = relationship("Produto", back_populates="equipamentos")
    cliente = relationship("Cliente", back_populates="equipamentos")
    fornecedor = relationship("Fornecedor", foreign_keys=[fornecedor_id])
    localizacao = relationship("Localizacao", back_populates="equipamentos")
    contrato = relationship("ContratoEquipamento", foreign_keys=[contrato_id])
    movimentacoes = relationship("Movimentacao", back_populates="equipamento")
    itens_inventario = relationship("InventarioItem", back_populates="equipamento")
    itens_separacao = relationship("SeparacaoItem", back_populates="equipamento")
