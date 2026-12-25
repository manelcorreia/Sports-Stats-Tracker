from core.exceptions import EquipaNaoExisteError, JogadorNaoExisteError
from models.jogador_model import JogadorModel
from repositories.equipa_repository import EquipaRepository
from repositories.jogador_repository import JogadorRepository
from schemas.jogador_schema import JogadorCreate, JogadorCampoResponse, GuardaRedesResponse, JogadorUpdate


class JogadorService:
    def __init__(self, session, repo: JogadorRepository, repo_equipa: EquipaRepository):
        self.session = session
        self.repo = repo
        self.repo_equipa = repo_equipa

    def novo_jogador(self, jogador: JogadorCreate) -> JogadorCampoResponse | GuardaRedesResponse:
        if self.repo_equipa.obter_equipa_por_id(jogador.equipa_id) is None:
            raise EquipaNaoExisteError("Não existe essa equipa")

        try:
            jogador_devolver = None
            if jogador.posicao == "guarda_redes":
                novo_jogador = self.repo.novo_guarda_redes(nome=jogador.nome, numero=jogador.numero, equipa_id=jogador.equipa_id, posicao=jogador.posicao)
                self.session.commit()
                self.session.refresh(novo_jogador)
                jogador_devolver = GuardaRedesResponse.model_validate(novo_jogador)

            if jogador.posicao == "jogador_campo":
                novo_jogador = self.repo.novo_jogador_campo(nome=jogador.nome, numero=jogador.numero, equipa_id=jogador.equipa_id, posicao=jogador.posicao)
                self.session.commit()
                self.session.refresh(novo_jogador)
                jogador_devolver = JogadorCampoResponse.model_validate(novo_jogador)
            return jogador_devolver
        except Exception:
            self.session.rollback()
            raise

    def ver_jogador_por_nome(self, jogador_nome: str) -> JogadorCampoResponse | GuardaRedesResponse:
        jogador = self.repo.obter_jogador_por_nome(jogador_nome)
        if jogador is None:
            raise JogadorNaoExisteError("Não existe jogador com esse nome")
        return self._para_response(jogador)

    def editar_jogador(self, dados: JogadorUpdate, jogador_nome: str) -> JogadorCampoResponse | GuardaRedesResponse:
        jogador = self.repo.obter_jogador_por_nome(jogador_nome)
        if jogador is None:
            raise JogadorNaoExisteError("Não existe jogador com esse nome")

        dados_ = dados.model_dump(exclude_unset=True, exclude_none=True)

        if "equipa_id" in dados_ and self.repo_equipa.obter_equipa_por_id(dados_["equipa_id"]) is None:
            raise EquipaNaoExisteError("Não existe essa equipa")

        try:
            jogador = self.repo.editar_jogador(dados_, jogador.nome)
            self.session.commit()
            self.session.refresh(jogador)
            return self._para_response(jogador)
        except Exception:
            self.session.rollback()
            raise

    def apagar_jogador(self, jogador_nome: str) -> None:
        jogador = self.repo.obter_jogador_por_nome(jogador_nome)
        if jogador is None:
            raise JogadorNaoExisteError("Não existe jogador com esse nome")
        try:
            self.repo.apagar_jogador(jogador.nome)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

    def jogador_com_mais_golos(self) -> list[JogadorCampoResponse] | None:
        final = []
        jogadores = self.repo.jogador_com_mais_golos()
        for j in jogadores:
            final.append(JogadorCampoResponse.model_validate(j))

        return final

    def jogador_com_mais_assistencias(self) -> list[JogadorCampoResponse] | None:
        final = []
        jogadores = self.repo.jogador_com_mais_assistencias()
        for j in jogadores:
            final.append(JogadorCampoResponse.model_validate(j))

        return final

    def lista_x_melhores_marcadores(self, limite: int = 10) -> list[JogadorCampoResponse]:
        final = []
        lista = self.repo.lista_x_melhores_marcadores(limite)
        for j in lista:
            final.append(JogadorCampoResponse.model_validate(j))

        return final

    def lista_x_melhores_assistentes(self, limite: int = 10) -> list[JogadorCampoResponse]:
        final = []
        lista = self.repo.lista_x_melhores_assistentes(limite)
        for j in lista:
            final.append(JogadorCampoResponse.model_validate(j))

        return final

    @staticmethod
    def _para_response(jogador: JogadorModel) -> JogadorCampoResponse | GuardaRedesResponse:
        if jogador.posicao == "guarda_redes":
            return GuardaRedesResponse.model_validate(jogador)
        return JogadorCampoResponse.model_validate(jogador)