from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models.campeonato_model import CampeonatoModel


class CampeonatoRepository:
    def __init__(self, session: Session):
        self.session = session

    def novo_campeonato(self, nome: str, numero_equipas: int) -> CampeonatoModel:
        novo = CampeonatoModel(nome=nome, numero_equipas=numero_equipas)
        self.session.add(novo)
        return novo

    def obter_por_nome(self, nome: str) -> CampeonatoModel | None:
        comando = select(CampeonatoModel).where(CampeonatoModel.nome == nome)
        return self.session.scalars(comando).one_or_none()

    def obter_por_id(self, campeonato_id: int) -> CampeonatoModel | None:
        return self.session.get(CampeonatoModel, campeonato_id)

    def editar_campeonato(self, dados: dict, campeonato_nome: str) -> CampeonatoModel:
        campeonato = self.obter_por_nome(campeonato_nome)

        for chave, valor in dados.items():
            setattr(campeonato, chave, valor)

        return campeonato

    def apagar_campeonato(self, campeonato_nome: str) -> None:
        campeonato = self.obter_por_nome(campeonato_nome)
        self.session.delete(campeonato)