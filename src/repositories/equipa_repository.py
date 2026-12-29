from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models.equipa_model import EquipaModel


class EquipaRepository:
    def __init__(self, session: Session):
        self.session = session

    def nova_equipa(self, nome: str, campeonato_id: int) -> EquipaModel:
        equipa = EquipaModel(nome=nome, campeonato_id=campeonato_id)
        self.session.add(equipa)
        return equipa

    def obter_equipa_por_nome(self, equipa_nome: str) -> EquipaModel | None:
        comando = select(EquipaModel).where(EquipaModel.nome == equipa_nome)
        return self.session.scalars(comando).one_or_none()

    def obter_equipa_por_id(self, equipa_id: int) -> EquipaModel | None:
        return self.session.get(EquipaModel, equipa_id)

    def editar_equipa(self, dados: dict, equipa_nome: str) -> EquipaModel:
        equipa = self.obter_equipa_por_nome(equipa_nome)

        for chave, valor in dados.items():
            setattr(equipa, chave, valor)

        return equipa

    def apagar_equipa(self, equipa_nome: str) -> None:
        equipa = self.obter_equipa_por_nome(equipa_nome)
        self.session.delete(equipa)