from sqlalchemy.orm import Session

from core.exceptions import JogoNaoExisteError, JogadorNaoExisteError, EstatisticaNaoExisteError, \
    EstatisticaJaExisteError, JogadorNaoPertenceAoJogoError
from repositories.estatistica_jogador_repository import EstatisticaJogadorRepository
from repositories.jogador_repository import JogadorRepository
from repositories.jogo_repository import JogoRepository
from schemas.estatistica_schema import EstatisticaUpdate, EstatisticaResponse, EstatisticaCreate, CAMPOS_ESTATISTICA


class EstatisticaJogadorService:
    def __init__(self, session: Session, repo: EstatisticaJogadorRepository, repo_jogo: JogoRepository, repo_jogador: JogadorRepository):
        self.session = session
        self.repo = repo
        self.repo_jogo = repo_jogo
        self.repo_jogador = repo_jogador

    @staticmethod
    def _ajustar_total(jogador, campo: str, diferenca: int) -> None:
        # nem todos os jogadores têm todos os campos (ex.: "golos" só existe no jogador de campo)
        if hasattr(jogador, campo):
            setattr(jogador, campo, getattr(jogador, campo) + diferenca)

    def _validar_jogo_e_jogador(self, jogo_id: int, jogador_id: int):
        jogo = self.repo_jogo.obter_jogo_por_id(jogo_id)
        if jogo is None:
            raise JogoNaoExisteError("Esse jogo não existe")

        jogador = self.repo_jogador.obter_jogador_por_id(jogador_id)
        if jogador is None:
            raise JogadorNaoExisteError("Esse jogador não existe")

        if jogador.equipa_id not in (jogo.equipa_casa_id, jogo.equipa_fora_id):
            raise JogadorNaoPertenceAoJogoError("Esse jogador não joga nesse jogo")

        return jogo, jogador

    def adicionar_estatistica(self, jogo_id: int, jogador_id: int, dados: EstatisticaCreate) -> EstatisticaResponse:
        _, jogador = self._validar_jogo_e_jogador(jogo_id, jogador_id)

        if self.repo.obter_estatistica(jogo_id, jogador_id) is not None:
            raise EstatisticaJaExisteError("Já existem estatísticas deste jogador neste jogo")

        valores = dados.model_dump()
        try:
            nova = self.repo.nova_estatistica(jogo_id, jogador_id, **valores)
            for campo, valor in valores.items():
                self._ajustar_total(jogador, campo, valor)
            self.session.commit()
            self.session.refresh(nova)
            return EstatisticaResponse.model_validate(nova)
        except Exception:
            self.session.rollback()
            raise

    def editar_estatistica(self, jogo_id: int, jogador_id: int, dados: EstatisticaUpdate) -> EstatisticaResponse:
        _, jogador = self._validar_jogo_e_jogador(jogo_id, jogador_id)

        est = self.repo.obter_estatistica(jogo_id, jogador_id)
        if est is None:
            raise EstatisticaNaoExisteError("Não existem estatísticas deste jogador neste jogo")

        dados_ = dados.model_dump(exclude_unset=True, exclude_none=True)
        try:
            for campo, novo in dados_.items():
                diferenca = novo - getattr(est, campo)
                setattr(est, campo, novo)
                self._ajustar_total(jogador, campo, diferenca)
            self.session.commit()
            self.session.refresh(est)
            return EstatisticaResponse.model_validate(est)
        except Exception:
            self.session.rollback()
            raise

    def apagar_estatistica(self, jogo_id: int, jogador_id: int) -> None:
        est = self.repo.obter_estatistica(jogo_id, jogador_id)
        if est is None:
            raise EstatisticaNaoExisteError("Não existem estatísticas deste jogador neste jogo")

        try:
            for campo in CAMPOS_ESTATISTICA:
                self._ajustar_total(est.jogador, campo, -getattr(est, campo))
            self.repo.apagar_estatistica(jogo_id, jogador_id)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise