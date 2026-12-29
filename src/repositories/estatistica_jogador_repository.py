from sqlalchemy.orm import Session

from src.models.estatistica_jogador_model import EstatisticaJogadorModel


class EstatisticaJogadorRepository:
    def __init__(self, session: Session):
        self.session = session

    def nova_estatistica(self, jogo_id: int, jogador_id: int, **valores) -> EstatisticaJogadorModel:
        est = EstatisticaJogadorModel(jogo_id=jogo_id, jogador_id=jogador_id, **valores)
        self.session.add(est)
        return est

    def obter_estatistica(self, jogo_id: int, jogador_id: int) -> EstatisticaJogadorModel | None:
        return self.session.get(EstatisticaJogadorModel, (jogo_id, jogador_id))

    def apagar_estatistica(self, jogo_id: int, jogador_id: int) -> None:
        est = self.obter_estatistica(jogo_id, jogador_id)
        self.session.delete(est)