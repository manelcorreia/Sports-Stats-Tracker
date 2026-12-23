from typing import TYPE_CHECKING

from sqlalchemy import ForeignKey
from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.models.base import Base

if TYPE_CHECKING:
    from src.models.jogo_model import JogoModel
    from src.models.jogador_model import JogadorModel

class EstatisticaJogadorModel(Base):
    __tablename__ = 'estatisticas_jogadores'

    jogo_id: Mapped[int] = mapped_column(ForeignKey('jogos.id', ondelete='CASCADE'), primary_key=True)
    jogador_id: Mapped[int] = mapped_column(ForeignKey('jogadores.id', ondelete='CASCADE'), primary_key=True)

    # comuns
    azuis: Mapped[int] = mapped_column(default=0)
    amarelos: Mapped[int] = mapped_column(default=0)
    cinco_inicial: Mapped[int] = mapped_column(default=0)
    minutos: Mapped[int] = mapped_column(default=0)
    # jogador de campo
    golos: Mapped[int] = mapped_column(default=0)
    assistencias: Mapped[int] = mapped_column(default=0)
    recuperacoes_bola: Mapped[int] = mapped_column(default=0)
    perdas_bola: Mapped[int] = mapped_column(default=0)
    plus_minus: Mapped[int] = mapped_column(default=0)
    faltas: Mapped[int] = mapped_column(default=0)
    # guarda_redes
    defesas: Mapped[int] = mapped_column(default=0)
    golos_sofridos: Mapped[int] = mapped_column(default=0)
    bolas_paradas_defendidas: Mapped[int] = mapped_column(default=0)
    bolas_paradas_sofridas: Mapped[int] = mapped_column(default=0)

    jogo: Mapped["JogoModel"] = relationship(back_populates="estatisticas")
    jogador: Mapped["JogadorModel"] = relationship(back_populates="estatisticas")