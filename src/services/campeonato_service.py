from sqlalchemy.orm import Session

from src.core.exceptions import NomeCampeonatoJaExisteError, CampeonatoNaoExisteError
from src.repositories.campeonato_repository import CampeonatoRepository
from src.schemas.campeonato_schema import CampeonatoCreate, CampeonatoResponse, CampeonatoUpdate


class CampeonatoService:
    def __init__(self, session: Session, repo: CampeonatoRepository):
        self.session = session
        self.repo = repo

    def novo_campeonato(self, campeonato: CampeonatoCreate) -> CampeonatoResponse:
        if self.repo.obter_por_nome(campeonato.nome) is not None:
            raise NomeCampeonatoJaExisteError("Já existe campeonato com esse nome")

        try:
            campeonato_novo = self.repo.novo_campeonato(campeonato.nome, campeonato.numero_equipas)
            self.session.commit()
            self.session.refresh(campeonato_novo)
            return CampeonatoResponse.model_validate(campeonato_novo)
        except Exception:
            self.session.rollback()
            raise

    def ver_campeonato_por_nome(self, campeonato_nome: str) -> CampeonatoResponse:
        campeonato = self.repo.obter_por_nome(campeonato_nome)
        if campeonato is None:
            raise CampeonatoNaoExisteError("Não existe campeonato com esse nome")
        return CampeonatoResponse.model_validate(campeonato)

    def editar_campeonato(self, dados: CampeonatoUpdate, campeonato_nome: str) -> CampeonatoResponse:
        campeonato = self.repo.obter_por_nome(campeonato_nome)
        if campeonato is None:
            raise CampeonatoNaoExisteError("Não existe campeonato com esse nome")
        dados_ = dados.model_dump(exclude_unset=True)

        try:
            campeonato_editado = self.repo.editar_campeonato(dados_, campeonato.nome)
            self.session.commit()
            self.session.refresh(campeonato_editado)
            return CampeonatoResponse.model_validate(campeonato_editado)
        except Exception:
            self.session.rollback()
            raise

    def apagar_campeonato(self, campeonato_nome: str) -> None:
        campeonato = self.ver_campeonato_por_nome(campeonato_nome)
        try:
            self.repo.apagar_campeonato(campeonato.nome)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise