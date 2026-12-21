from sqlalchemy import select
from sqlalchemy.orm import Session

from models.jogador_model import JogadorDeCampo, GuardaRedes, JogadorModel


class JogadorRepository:
    def __init__(self, session: Session):
        self.session = session

    def novo_jogador_campo(self, nome: str, numero: int, equipa_id: int, posicao: str = "jogador_campo") -> JogadorDeCampo:
        novo = JogadorDeCampo(nome=nome, numero=numero, equipa_id=equipa_id, posicao=posicao)
        self.session.add(novo)
        return novo

    def novo_guarda_redes(self, nome: str, numero: int, equipa_id: int, posicao: str = "guarda_redes") -> GuardaRedes:
        novo = GuardaRedes(nome=nome, numero=numero, equipa_id=equipa_id, posicao=posicao)
        self.session.add(novo)
        return novo

    def obter_jogador_por_nome(self, nome: str) -> JogadorModel | None:
        comando = select(JogadorModel).where(JogadorModel.nome == nome)
        return self.session.scalars(comando).one_or_none()

    def obter_jogador_por_id(self, jogador_id: int) -> JogadorModel | None:
        return self.session.get(JogadorModel, jogador_id)

    def editar_jogador(self, dados: dict, nome: str) -> JogadorModel:
        jogador = self.obter_jogador_por_nome(nome)

        for chave, valor in dados.items():
            setattr(jogador, chave, valor)

        return jogador

    def apagar_jogador(self, nome: str) -> None:
        jogador = self.obter_jogador_por_nome(nome)
        self.session.delete(jogador)