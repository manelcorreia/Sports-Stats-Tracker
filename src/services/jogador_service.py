from core.exceptions import EquipaNaoExisteError, JogadorNaoExisteError
from repositories.equipa_repository import EquipaRepository
from repositories.jogador_repository import JogadorRepository
from schemas.jogador_schema import JogadorCreate, JogadorCampoResponse, GuardaRedesResponse, JogadorCampoUpdate, \
    GuardaRedesUpdate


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
        if jogador.posicao == "guarda_redes":
            return GuardaRedesResponse.model_validate(jogador)
        else:
            return JogadorCampoResponse.model_validate(jogador)

    def editar_jogador_campo(self, dados: JogadorCampoUpdate, jogador_nome: str) -> JogadorCampoResponse:
        jogador = self.repo.obter_jogador_por_nome(jogador_nome)
        if jogador is None:
            raise JogadorNaoExisteError("Não existe jogador com esse nome")
        dados_ = dados.model_dump(exclude_unset=True)

        try:
            jogador_devolver = self.repo.editar_jogador(dados_, jogador.nome)
            self.session.commit()
            self.session.refresh(jogador_devolver)
            return JogadorCampoResponse.model_validate(jogador_devolver)
        except Exception:
            self.session.rollback()
            raise

    def editar_guarda_redes(self, dados: GuardaRedesUpdate, jogador_nome: str) -> GuardaRedesResponse:
        jogador = self.repo.obter_jogador_por_nome(jogador_nome)
        if jogador is None:
            raise JogadorNaoExisteError("Não existe jogador com esse nome")
        dados_ = dados.model_dump(exclude_unset=True)

        try:
            jogador_devolver = self.repo.editar_jogador(dados_, jogador.nome)
            self.session.commit()
            self.session.refresh(jogador_devolver)
            return GuardaRedesResponse.model_validate(jogador_devolver)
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