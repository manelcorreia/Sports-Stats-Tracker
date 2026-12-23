from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import mapped_column, Mapped

from src.models.base import Base


class UtilizadorModel(Base):
    __tablename__ = 'utilizadores'

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(unique=True)
    password_hash: Mapped[str] = mapped_column(String(250))
    cargo: Mapped[str] = mapped_column(String(6), default='user')

    equipa_id: Mapped[int] = mapped_column(ForeignKey('equipas.id'), nullable=True)