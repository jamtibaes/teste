from sqlalchemy import String, Boolean, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
import enum

from app.database import Base
from app.models.base_mixin import TimestampMixin


class RoleEnum(str, enum.Enum):
    admin = "admin"
    vendedor = "vendedor"
    tecnico = "tecnico"


class Usuario(Base, TimestampMixin):
    __tablename__ = "usuarios"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(150))
    email: Mapped[str] = mapped_column(String(200), unique=True, index=True)
    senha_hash: Mapped[str] = mapped_column(String(256))
    role: Mapped[RoleEnum] = mapped_column(Enum(RoleEnum), default=RoleEnum.vendedor)
    ativo: Mapped[bool] = mapped_column(Boolean, default=True)
