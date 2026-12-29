from sqlalchemy.orm import Session

from src.core.exceptions import CampeonatoNaoExisteError, EquipaNaoExisteError, PermissaoNegadaError
from src.repositories.campeonato_repository import CampeonatoRepository
from src.repositories.equipa_repository import EquipaRepository
from src.schemas.equipa_schema import EquipaCreate, EquipaResponse, EquipaUpdate
from src.schemas.utilizador_schema import UtilizadorResponse


class EquipaService:
    def __init__(self, session: Session, repo: EquipaRepository, repo_campeonato: CampeonatoRepository):
        self.session = session
        self.repo = repo
        self.repo_campeonato = repo_campeonato

    def nova_equipa(self, equipa: EquipaCreate) -> EquipaResponse:
        if self.repo_campeonato.obter_por_id(equipa.campeonato_id) is None:
            raise CampeonatoNaoExisteError("Não existe esse campeonato")

        try:
            equipa_nova = self.repo.nova_equipa(nome=equipa.nome, campeonato_id=equipa.campeonato_id)
            self.session.commit()
            self.session.refresh(equipa_nova)
            return EquipaResponse.model_validate(equipa_nova)
        except Exception:
            self.session.rollback()
            raise

    def ver_equipa_por_nome(self, equipa_nome: str) -> EquipaResponse:
        equipa = self.repo.obter_equipa_por_nome(equipa_nome)
        if equipa is None:
            raise EquipaNaoExisteError("Não existe essa equipa")
        return EquipaResponse.model_validate(equipa)

    def editar_equipa(self, utilizador: UtilizadorResponse, dados: EquipaUpdate, equipa_nome: str) -> EquipaResponse:
        equipa = self.ver_equipa_por_nome(equipa_nome)
        if utilizador.equipa_id != equipa.id:
            raise PermissaoNegadaError("Não é responsavel desta equipa")
        dados_ = dados.model_dump(exclude_unset=True)
        try:
            equipa_editada = self.repo.editar_equipa(dados_, equipa.nome)
            self.session.commit()
            self.session.refresh(equipa_editada)
            return EquipaResponse.model_validate(equipa_editada)
        except Exception:
            self.session.rollback()
            raise

    def apagar_equipa(self, equipa_nome: str) -> None:
        equipa = self.ver_equipa_por_nome(equipa_nome)
        try:
            self.repo.apagar_equipa(equipa.nome)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise