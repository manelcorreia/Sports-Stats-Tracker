from datetime import datetime

from sqlalchemy.orm import Session

from src.models.jogo_model import JogoModel


class JogoRepository:
    def __init__(self, session: Session):
        self.session = session

    def novo_jogo(self, data: datetime, golos_casa: int, golos_fora: int, equipa_casa_id: int, equipa_fora_id: int, campeonato_id: int) -> JogoModel:
        novo = JogoModel(data=data, golos_casa=golos_casa, golos_fora=golos_fora, equipa_casa_id=equipa_casa_id, equipa_fora_id=equipa_fora_id, campeonato_id=campeonato_id)
        self.session.add(novo)
        return novo

    def obter_jogo_por_id(self, jogo_id: int) -> JogoModel | None:
        return self.session.get(JogoModel, jogo_id)

    def editar_jogo(self, dados: dict, jogo_id: int) -> JogoModel:
        jogo = self.obter_jogo_por_id(jogo_id)

        for chave, valor in dados.items():
            setattr(jogo, chave, valor)

        return jogo

    def apagar_jogo(self, jogo_id: int) -> None:
        jogo = self.obter_jogo_por_id(jogo_id)
        self.session.delete(jogo)