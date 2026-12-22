from typing import TYPE_CHECKING

from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from src.models.base import Base

if TYPE_CHECKING:
    from src.models.equipa_model import EquipaModel
    from src.models.estatistica_jogador_model import EstatisticaJogadorModel

class JogadorModel(Base):
    __tablename__ = 'jogadores'

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), unique=True)
    numero: Mapped[int]
    azuis: Mapped[int] = mapped_column(default=0)
    amarelos: Mapped[int] = mapped_column(default=0)
    cinco_inicial: Mapped[int] = mapped_column(default=0)
    minutos: Mapped[int] = mapped_column(default=0)

    equipa_id: Mapped[int] = mapped_column(ForeignKey('equipas.id', ondelete="CASCADE"))

    posicao: Mapped[str] = mapped_column(String(50))

    __mapper_args__ = {
        'polymorphic_identity': 'jogador',
        'polymorphic_on': posicao,
    }

    equipa: Mapped["EquipaModel"] = relationship(back_populates="jogadores")
    estatisticas: Mapped[list["EstatisticaJogadorModel"]] = relationship(back_populates="jogador", cascade="all, delete-orphan")

class GuardaRedes(JogadorModel):
    __tablename__ = 'guarda_redes'

    id: Mapped[int] = mapped_column(ForeignKey("jogadores.id", ondelete="CASCADE"), primary_key=True)
    defesas: Mapped[int] = mapped_column(default=0)
    golos_sofridos: Mapped[int] = mapped_column(default=0)
    bolas_paradas_defendidas: Mapped[int] = mapped_column(default=0)
    bolas_paradas_sofridas: Mapped[int] = mapped_column(default=0)

    __mapper_args__ = {
        'polymorphic_identity': 'guarda_redes',
    }

class JogadorDeCampo(JogadorModel):
    __tablename__ = 'jogadores_campo'

    id: Mapped[int] = mapped_column(ForeignKey("jogadores.id", ondelete="CASCADE"), primary_key=True)
    golos: Mapped[int] = mapped_column(default=0)
    assistencias: Mapped[int] = mapped_column(default=0)
    recuperacoes_bola: Mapped[int] = mapped_column(default=0)
    perdas_bola: Mapped[int] = mapped_column(default=0)
    plus_minus: Mapped[int] = mapped_column(default=0)
    faltas: Mapped[int] = mapped_column(default=0)

    __mapper_args__ = {
        'polymorphic_identity': 'jogador_campo',
    }