from datetime import datetime
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import Base

if TYPE_CHECKING:
    from src.models.campeonato_model import CampeonatoModel
    from src.models.equipa_model import EquipaModel
    from src.models.estatistica_jogador_model import EstatisticaJogadorModel

class JogoModel(Base):
    __tablename__ = "jogos"

    id: Mapped[int] = mapped_column(primary_key=True)
    data: Mapped[datetime] = mapped_column(DateTime, default=datetime.now)
    golos_casa: Mapped[int] = mapped_column(default=0)
    golos_fora: Mapped[int] = mapped_column(default=0)

    campeonato_id: Mapped[int] = mapped_column(ForeignKey("campeonatos.id", ondelete="CASCADE"))
    equipa_casa_id: Mapped[int] = mapped_column(ForeignKey('equipas.id', ondelete="CASCADE"))
    equipa_fora_id: Mapped[int] = mapped_column(ForeignKey('equipas.id', ondelete="CASCADE"))

    equipa_casa: Mapped["EquipaModel"] = relationship(back_populates="jogos_casa", foreign_keys=[equipa_casa_id])
    equipa_fora: Mapped["EquipaModel"] = relationship(back_populates="jogos_fora", foreign_keys=[equipa_fora_id])
    campeonato: Mapped["CampeonatoModel"] = relationship(back_populates="jogos")
    estatisticas: Mapped[list["EstatisticaJogadorModel"]] = relationship(back_populates="jogo", cascade="all, delete-orphan")