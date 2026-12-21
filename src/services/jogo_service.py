from core.exceptions import CampeonatoNaoExisteError, EquipaNaoExisteError, JogoNaoExisteError
from models.equipa_model import EquipaModel
from repositories.campeonato_repository import CampeonatoRepository
from repositories.equipa_repository import EquipaRepository
from repositories.jogo_repository import JogoRepository
from schemas.estatistica_schema import CAMPOS_ESTATISTICA
from schemas.jogo_schema import JogoCreate, JogoResponse, JogoUpdate


class JogoService:
    def __init__(self, session, repo: JogoRepository, repo_campeonato: CampeonatoRepository, repo_equipa: EquipaRepository):
        self.session = session
        self.repo = repo
        self.repo_campeonato = repo_campeonato
        self.repo_equipa = repo_equipa

    def novo_jogo(self, jogo: JogoCreate) -> JogoResponse:
        if self.repo_campeonato.obter_por_id(jogo.campeonato_id) is None:
            raise CampeonatoNaoExisteError("Não existe esse campeonato")

        equipa_casa = self.repo_equipa.obter_equipa_por_id(jogo.equipa_casa_id)
        equipa_fora = self.repo_equipa.obter_equipa_por_id(jogo.equipa_fora_id)
        if equipa_casa is None or equipa_fora is None:
            raise EquipaNaoExisteError("Não existe essa equipa")

        try:
            self._aplicar_resultado(equipa_casa, equipa_fora, jogo.golos_casa, jogo.golos_fora, +1)
            novo = self.repo.novo_jogo(
                data=jogo.data, golos_casa=jogo.golos_casa, golos_fora=jogo.golos_fora,
                equipa_casa_id=jogo.equipa_casa_id, equipa_fora_id=jogo.equipa_fora_id,
                campeonato_id=jogo.campeonato_id,
            )
            self.session.commit()
            self.session.refresh(novo)
            return JogoResponse.model_validate(novo)
        except Exception:
            self.session.rollback()
            raise

    def editar_jogo(self, dados: JogoUpdate, jogo_id: int) -> JogoResponse:
        jogo = self.repo.obter_jogo_por_id(jogo_id)
        if jogo is None:
            raise JogoNaoExisteError("Esse jogo não existe")

        dados_ = dados.model_dump(exclude_unset=True)

        casa_id = dados_.get("equipa_casa_id", jogo.equipa_casa_id)
        fora_id = dados_.get("equipa_fora_id", jogo.equipa_fora_id)
        golos_casa = dados_.get("golos_casa", jogo.golos_casa)
        golos_fora = dados_.get("golos_fora", jogo.golos_fora)

        nova_casa = self.repo_equipa.obter_equipa_por_id(casa_id)
        nova_fora = self.repo_equipa.obter_equipa_por_id(fora_id)
        if nova_casa is None or nova_fora is None:
            raise EquipaNaoExisteError("Não existe essa equipa")

        if "campeonato_id" in dados_ and self.repo_campeonato.obter_por_id(dados_["campeonato_id"]) is None:
            raise CampeonatoNaoExisteError("Não existe esse campeonato")

        antiga_casa = jogo.equipa_casa
        antiga_fora = jogo.equipa_fora

        try:
            self._aplicar_resultado(antiga_casa, antiga_fora, jogo.golos_casa, jogo.golos_fora, -1)
            self._aplicar_resultado(nova_casa, nova_fora, golos_casa, golos_fora, +1)
            self.repo.editar_jogo(dados_, jogo.id)
            self.session.commit()
            self.session.refresh(jogo)
            return JogoResponse.model_validate(jogo)
        except Exception:
            self.session.rollback()
            raise

    def apagar_jogo(self, jogo_id: int) -> None:
        jogo = self.repo.obter_jogo_por_id(jogo_id)
        if jogo is None:
            raise JogoNaoExisteError("Esse jogo não existe")
        try:
            self._aplicar_resultado(jogo.equipa_casa, jogo.equipa_fora, jogo.golos_casa, jogo.golos_fora, -1)
            for est in jogo.estatisticas:
                for campo in CAMPOS_ESTATISTICA:
                    if hasattr(est.jogador, campo):
                        setattr(est.jogador, campo, getattr(est.jogador, campo) - getattr(est, campo))
            self.repo.apagar_jogo(jogo.id)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

    @staticmethod
    def _aplicar_resultado(casa: EquipaModel, fora: EquipaModel, golos_casa: int, golos_fora: int, sinal: int) -> None:
        casa.golos_marcados += sinal * golos_casa
        casa.golos_sofridos += sinal * golos_fora
        fora.golos_marcados += sinal * golos_fora
        fora.golos_sofridos += sinal * golos_casa

        if golos_casa > golos_fora:
            casa.vitorias += sinal
            fora.derrotas += sinal
        elif golos_casa < golos_fora:
            fora.vitorias += sinal
            casa.derrotas += sinal
        else:
            casa.empates += sinal
            fora.empates += sinal