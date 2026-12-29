from src.core.exceptions import EquipaNaoExisteError, JogadorNaoExisteError
from src.models.jogador_model import JogadorModel
from src.repositories.equipa_repository import EquipaRepository
from src.repositories.jogador_repository import JogadorRepository
from src.schemas.jogador_schema import JogadorCreate, JogadorCampoResponse, GuardaRedesResponse, JogadorUpdate, \
    JogadorResponse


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

    def jogadores_com_mais_golos(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_com_mais_golos()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def jogadores_com_mais_assistencias(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_com_mais_assistencias()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def lista_x_melhores_marcadores(self, limite: int = 10) -> list[JogadorCampoResponse]:
        lista = self.repo.lista_x_melhores_marcadores(limite)
        return [JogadorCampoResponse.model_validate(j) for j in lista]

    def lista_x_melhores_assistentes(self, limite: int = 10) -> list[JogadorCampoResponse]:
        lista = self.repo.lista_x_melhores_assistentes(limite)
        return [JogadorCampoResponse.model_validate(j) for j in lista]

    def jogador_com_mais_recuperacoes_bola(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_com_mais_recuperacoes_bola()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def jogador_com_menos_perdas_bola(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_com_menos_perdas_bola()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def lista_jogadores_mais_recuperacoes(self, limite: int = 10) -> list[JogadorCampoResponse]:
        jogadores = self.repo.lista_jogadores_com_mais_recuperacoes_bola(limite)
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def lista_jogadores_menos_perdas(self, limite: int = 10) -> list[JogadorCampoResponse]:
        jogadores = self.repo.lista_jogadores_com_menos_perdas_bola(limite)
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def jogador_com_melhor_plus_minus(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_com_melhor_plus_minus()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def jogador_com_menos_faltas(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_com_menos_faltas()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def lista_com_x_jogadores_com_melhor_plus_minus(self, limite: int = 10) -> list[JogadorCampoResponse]:
        jogadores = self.repo.lista_x_jogadores_com_maior_plus_minus(limite)
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def lista_com_x_jogadores_com_menos_faltas(self, limite: int = 10) -> list[JogadorCampoResponse]:
        jogadores = self.repo.lista_x_jogadores_com_menos_faltas(limite)
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def guarda_redes_com_mais_defesas(self) -> list[GuardaRedesResponse]:
        jogadores = self.repo.guarda_redes_com_mais_defesas()
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def guarda_redes_com_menos_golos_sofridos(self) -> list[GuardaRedesResponse]:
        jogadores = self.repo.guarda_redes_com_menos_golos_sofridos()
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def guarda_redes_com_mais_bolas_paradas_defendidas(self) -> list[GuardaRedesResponse]:
        jogadores = self.repo.guarda_redes_com_mais_bolas_paradas_defendidas()
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def guarda_redes_com_menos_bolas_paradas_sofridas(self) -> list[GuardaRedesResponse]:
        jogadores = self.repo.guarda_redes_com_menos_bolas_paradas_sofridas()
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def lista_x_guarda_redes_com_mais_defesas(self, limite: int = 10) -> list[GuardaRedesResponse]:
        jogadores = self.repo.lista_x_guarda_redes_com_mais_defesas(limite)
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def lista_x_guarda_redes_com_menos_golos_sofridos(self, limite: int = 10) -> list[GuardaRedesResponse]:
        jogadores = self.repo.lista_x_guarda_redes_com_menos_golos_sofridos(limite)
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def lista_x_guarda_redes_com_mais_bolas_paradas_defendidas(self, limite: int = 10) -> list[GuardaRedesResponse]:
        jogadores = self.repo.lista_x_guarda_redes_com_mais_bolas_paradas_defendidas(limite)
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def lista_x_guarda_redes_com_menos_bolas_paradas_sofridas(self, limite: int = 10) -> list[GuardaRedesResponse]:
        jogadores = self.repo.lista_x_guarda_redes_com_menos_bolas_paradas_sofridas(limite)
        return [GuardaRedesResponse.model_validate(g) for g in jogadores]

    def ver_jogador_com_mais_minutos(self) -> list[JogadorResponse]:
        jogadores = self.repo.jogador_com_mais_minutos()
        return [JogadorResponse.model_validate(j) for j in jogadores]

    def ver_jogador_campo_com_mais_minutos(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_de_campo_com_mais_minutos()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def ver_jogador_com_menos_azuis(self) -> list[JogadorResponse]:
        jogadores = self.repo.jogador_com_menos_azuis()
        return [JogadorResponse.model_validate(j) for j in jogadores]

    def ver_jogador_campo_com_menos_azuis(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_de_campo_com_menos_azuis()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def ver_jogador_com_menos_amarelos(self) -> list[JogadorResponse]:
        jogadores = self.repo.jogador_com_menos_amarelos()
        return [JogadorResponse.model_validate(j) for j in jogadores]

    def ver_jogador_campo_com_menos_amarelos(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_de_campo_com_menos_amarelos()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    def ver_jogador_com_mais_5_iniciais(self) -> list[JogadorResponse]:
        jogadores = self.repo.jogador_com_mais_5_iniciais()
        return [JogadorResponse.model_validate(j) for j in jogadores]

    def ver_jogador_campo_com_mais_5_iniciais(self) -> list[JogadorCampoResponse]:
        jogadores = self.repo.jogador_de_campo_com_mais_5_iniciais()
        return [JogadorCampoResponse.model_validate(j) for j in jogadores]

    @staticmethod
    def _para_response(jogador: JogadorModel) -> JogadorCampoResponse | GuardaRedesResponse:
        if jogador.posicao == "guarda_redes":
            return GuardaRedesResponse.model_validate(jogador)
        return JogadorCampoResponse.model_validate(jogador)