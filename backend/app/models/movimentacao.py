from sqlalchemy import String, ForeignKey, Enum, Date, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class TipoMovimentacaoEnum(str, enum.Enum):
    recebimento = "recebimento"
    transferencia = "transferencia"
    envio = "envio"
    retorno = "retorno"
    inventario = "inventario"
    manutencao = "manutencao"
    baixa = "baixa"


class Movimentacao(Base, TimestampMixin):
    __tablename__ = "movimentacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    equipamento_id: Mapped[int] = mapped_column(ForeignKey("equipamentos.id"))
    tipo: Mapped[TipoMovimentacaoEnum] = mapped_column(Enum(TipoMovimentacaoEnum))
    localizacao_origem_id: Mapped[int | None] = mapped_column(ForeignKey("localizacoes.id"), nullable=True)
    localizacao_destino_id: Mapped[int | None] = mapped_column(ForeignKey("localizacoes.id"), nullable=True)
    cliente_id: Mapped[int | None] = mapped_column(ForeignKey("clientes.id"), nullable=True)
    contrato_id: Mapped[int | None] = mapped_column(ForeignKey("contratos_equipamento.id"), nullable=True)
    data: Mapped[str] = mapped_column(Date)
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    observacao: Mapped[str | None] = mapped_column(Text, nullable=True)

    equipamento = relationship("Equipamento", back_populates="movimentacoes")
    localizacao_origem = relationship("Localizacao", foreign_keys=[localizacao_origem_id])
    localizacao_destino = relationship("Localizacao", foreign_keys=[localizacao_destino_id])
    cliente = relationship("Cliente", foreign_keys=[cliente_id])
