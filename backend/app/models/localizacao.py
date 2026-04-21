from sqlalchemy import String, ForeignKey, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class TipoLocalizacaoEnum(str, enum.Enum):
    estoque = "estoque"
    armario = "armario"
    prateleira = "prateleira"
    cliente = "cliente"
    manutencao = "manutencao"


class Localizacao(Base, TimestampMixin):
    __tablename__ = "localizacoes"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(150))
    tipo: Mapped[TipoLocalizacaoEnum] = mapped_column(Enum(TipoLocalizacaoEnum))
    localizacao_pai_id: Mapped[int | None] = mapped_column(ForeignKey("localizacoes.id"), nullable=True)

    pai = relationship("Localizacao", remote_side="Localizacao.id", back_populates="filhos")
    filhos = relationship("Localizacao", back_populates="pai")
    equipamentos = relationship("Equipamento", back_populates="localizacao")
    inventarios = relationship("Inventario", back_populates="localizacao")
