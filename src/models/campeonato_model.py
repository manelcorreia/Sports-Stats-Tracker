from typing import TYPE_CHECKING

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import Base

if TYPE_CHECKING:
    from src.models.equipa_model import EquipaModel
    from src.models.jogo_model import JogoModel

class CampeonatoModel(Base):
    __tablename__ = "campeonatos"

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), unique=True)
    numero_equipas: Mapped[int]

    equipas: Mapped[list["EquipaModel"]] = relationship(back_populates="campeonato", cascade="all, delete-orphan", lazy="selectin")
    jogos: Mapped[list["JogoModel"]] = relationship(back_populates="campeonato", cascade="all, delete-orphan", lazy="selectin")