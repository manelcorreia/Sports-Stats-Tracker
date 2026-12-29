from typing import Generator, Annotated

from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from src.core.engine import SessionLocal
from src.core.exceptions import PermissaoNegadaError
from src.core.rate_limit import LimitadorTentativas
from src.repositories.auth_repository import AuthRepository
from src.repositories.campeonato_repository import CampeonatoRepository
from src.repositories.equipa_repository import EquipaRepository
from src.repositories.estatistica_jogador_repository import EstatisticaJogadorRepository
from src.repositories.jogador_repository import JogadorRepository
from src.repositories.jogo_repository import JogoRepository
from src.schemas.utilizador_schema import UtilizadorResponse
from src.services.auth_service import AuthService
from src.services.campeonato_service import CampeonatoService
from src.services.equipa_service import EquipaService
from src.services.estatistica_jogador_service import EstatisticaJogadorService
from src.services.jogador_service import JogadorService
from src.services.jogo_service import JogoService

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
limitador = LimitadorTentativas(5, 15 * 60)

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

DbSession = Annotated[Session, Depends(get_db)]
TokenDep = Annotated[str, Depends(oauth2_scheme)]

def get_campeonato_service(db: DbSession) -> CampeonatoService:
    repo = CampeonatoRepository(db)
    return CampeonatoService(db, repo)

CampeonatoServiceDep = Annotated[CampeonatoService, Depends(get_campeonato_service)]

def get_equipa_service(db: DbSession) -> EquipaService:
    repo = EquipaRepository(db)
    repo_campeonato = CampeonatoRepository(db)
    return EquipaService(db, repo, repo_campeonato)

EquipaServiceDep = Annotated[EquipaService, Depends(get_equipa_service)]

def get_estatistica_jogador_service(db: DbSession) -> EstatisticaJogadorService:
    repo = EstatisticaJogadorRepository(db)
    repo_jogo = JogoRepository(db)
    repo_jogador = JogadorRepository(db)
    return EstatisticaJogadorService(db, repo, repo_jogo, repo_jogador)

EstatisticaJogadorServiceDep = Annotated[EstatisticaJogadorService, Depends(get_estatistica_jogador_service)]

def get_jogador_service(db: DbSession) -> JogadorService:
    repo = JogadorRepository(db)
    repo_equipa = EquipaRepository(db)
    return JogadorService(db, repo, repo_equipa)

JogadorServiceDep = Annotated[JogadorService, Depends(get_jogador_service)]

def get_jogo_service(db: DbSession) -> JogoService:
    repo = JogoRepository(db)
    repo_campeonato = CampeonatoRepository(db)
    repo_equipa = EquipaRepository(db)
    repo_jogador = JogadorRepository(db)
    repo_estatistica_jogador = EstatisticaJogadorRepository(db)
    return JogoService(db, repo, repo_campeonato, repo_equipa, repo_jogador, repo_estatistica_jogador)

JogoServiceDep = Annotated[JogoService, Depends(get_jogo_service)]

def get_auth_service(db: DbSession) -> AuthService:
    repo = AuthRepository(db)
    return AuthService(db, repo, limitador)

AuthServiceDep = Annotated[AuthService, Depends(get_auth_service)]

def get_current_user(token: str, service: AuthServiceDep) -> UtilizadorResponse:
    return service.utilizador_do_token(token)

CurrentUser = Annotated[UtilizadorResponse, Depends(get_current_user)]

def require_role(*cargos):
    def verificar(utilizador: CurrentUser) -> UtilizadorResponse:
        if utilizador.cargo not in cargos:
            raise PermissaoNegadaError("Não tem permissão para fazer isso")
        return utilizador
    return verificar

AdminDep = Annotated[UtilizadorResponse, Depends(require_role("admin"))]

AdminOuResponsavelDep = Annotated[UtilizadorResponse, Depends(require_role("admin", "responsavel_equipa"))]