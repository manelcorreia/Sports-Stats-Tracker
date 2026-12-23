import pytest
from sqlalchemy import create_engine, event
from sqlalchemy.pool import StaticPool
from sqlalchemy.orm import sessionmaker

from src.core.security import hash_password
from src.repositories.equipa_repository import EquipaRepository
from src.repositories.estatistica_jogador_repository import EstatisticaJogadorRepository
from src.repositories.jogador_repository import JogadorRepository
from src.repositories.jogo_repository import JogoRepository
from src.repositories.auth_repository import AuthRepository
from src.repositories.campeonato_repository import CampeonatoRepository
from src.models.base import Base


@pytest.fixture
def session():
    """Sessão ligada a uma BD SQLite em memória, nova para cada teste."""
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )


    @event.listens_for(engine, "connect")
    def _ativar_fks(dbapi_conn, _):
        dbapi_conn.execute("PRAGMA foreign_keys=ON")

    Base.metadata.create_all(engine)
    with sessionmaker(bind=engine)() as session:
        yield session
    engine.dispose()


@pytest.fixture
def repo(session):
    """Repositório já ligado à sessão de teste."""
    return AuthRepository(session)

@pytest.fixture
def repo_campeonato(session):
    return CampeonatoRepository(session)

@pytest.fixture
def repo_equipa(session):
    return EquipaRepository(session)

@pytest.fixture
def repo_estatistica_jogador(session):
    return EstatisticaJogadorRepository(session)

@pytest.fixture
def repo_jogador(session):
    return JogadorRepository(session)

@pytest.fixture
def repo_jogo(session):
    return JogoRepository(session)

@pytest.fixture
def token_de(client, session):
    """Cria um utilizador na BD, faz login e devolve o cabeçalho de autorização"""
    def _token(nome: str, nome_utilizador: str, email:str, password: str = "Segredo123", cargo: str = None):
        with session as s:
            s.add(UtilizadorModel(nome=nome, nome_utilizador=nome_utilizador, email=email, password_hash=hash_password(password), cargo=cargo))

            s.commit()

        login = {"username": nome_utilizador, "password": password}
        resposta = client.post("/auth/login", data=login)
        return {"Authorization": f"Bearer {resposta.json() ['access_token']}"}
    return _token