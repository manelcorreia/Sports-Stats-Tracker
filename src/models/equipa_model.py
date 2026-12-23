from typing import TYPE_CHECKING

from sqlalchemy import Computed, ForeignKey, String
from sqlalchemy.orm import mapped_column, Mapped, relationship

from src.models.base import Base

if TYPE_CHECKING:
    from src.models.jogador_model import JogadorModel
    from src.models.jogo_model import JogoModel
    from src.models.campeonato_model import CampeonatoModel

class EquipaModel(Base):
    __tablename__ = 'equipas'

    id: Mapped[int] = mapped_column(primary_key=True)
    nome: Mapped[str] = mapped_column(String(120), unique=True)
    vitorias: Mapped[int] = mapped_column(default=0)
    empates: Mapped[int] = mapped_column(default=0)
    derrotas: Mapped[int] = mapped_column(default=0)
    golos_marcados: Mapped[int] = mapped_column(default=0)
    golos_sofridos: Mapped[int] = mapped_column(default=0)

    campeonato_id: Mapped[int] = mapped_column(ForeignKey('campeonatos.id', ondelete='CASCADE'))
    responsavel_id: Mapped[int] = mapped_column(ForeignKey('utilizadores.id'), nullable=True)

    diferenca_golos: Mapped[int] = mapped_column(
        Computed("golos_marcados - golos_sofridos", persisted=True)
    )

    jogos_casa: Mapped[list["JogoModel"]] = relationship(back_populates="equipa_casa", foreign_keys="[JogoModel.equipa_casa_id]")
    jogos_fora: Mapped[list["JogoModel"]] = relationship(back_populates="equipa_fora", foreign_keys="[JogoModel.equipa_fora_id]")

    jogadores: Mapped[list["JogadorModel"]] = relationship(back_populates="equipa", cascade="all, delete-orphan", lazy="selectin")
    campeonato: Mapped["CampeonatoModel"] = relationship(back_populates="equipas")

    @property
    def todos_jogos(self) -> list["JogoModel"]:
        return self.jogos_casa + self.jogos_fora