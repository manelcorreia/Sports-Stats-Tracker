from datetime import timedelta

from sqlalchemy.orm import Session

from src.core.config import ACCESS_TOKEN_MINUTES, REFRESH_TOKEN_DAYS
from src.core.exceptions import CredenciaisInvalidas, UtilizadorNaoEncontradoError, TokenInvalidoError, \
    DemasiadasTentativasLogin
from src.core.rate_limit import LimitadorTentativas
from src.core.security import hash_password, criar_token, ler_token, verify_password
from src.repositories.auth_repository import AuthRepository
from src.schemas.utilizador_schema import UtilizadorCreate, UtilizadorResponse, UtilizadorUpdate, TokenResponse


class AuthService:
    def __init__(self, session: Session, repo: AuthRepository, limitador: LimitadorTentativas):
        self.session = session
        self.repo = repo
        self.limitador = limitador

    def registar(self, utilizador: UtilizadorCreate) -> UtilizadorResponse:
        if self.repo.obter_por_email(str(utilizador.email)) is not None:
            raise CredenciaisInvalidas("Credenciais inválidas")

        try:
            novo = self.repo.novo_utilizador(email=str(utilizador.email), password=hash_password(utilizador.password))
            self.session.commit()
            self.session.refresh(novo)
            return UtilizadorResponse.model_validate(novo)
        except Exception:
            self.session.rollback()
            raise

    def login(self, email: str, password: str) -> TokenResponse:
        if self.limitador.bloqueado(email):
            raise DemasiadasTentativasLogin("Login bloqueado por demasiadas tentativas")
        utilizador = self.repo.obter_por_email(email)
        if utilizador is None:
            raise CredenciaisInvalidas("Credenciais Inválidas")

        if not verify_password(password, utilizador.password_hash):
            self.limitador.registar_falha(email)
            raise CredenciaisInvalidas("Credenciais Inválidas")

        self.limitador.limpar_falhas(email)
        return self._tokens(utilizador.id)

    def editar_utilizador(self, dados: UtilizadorUpdate, utilizador_id: int) -> UtilizadorResponse:
        utilizador = self.repo.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise UtilizadorNaoEncontradoError("Não existe esse utilizador")

        if dados.email is not None and str(dados.email) != utilizador.email:
            if self.repo.obter_por_email(str(utilizador.email)) is not None:
                raise CredenciaisInvalidas("Credenciais invalidas")

        dados_ = dados.model_dump(exclude_unset=True)
        if "password" in dados_:
            dados_["password_hash"] = hash_password(dados_.pop("password"))

        try:
            editado = self.repo.editar_utilizador(dados_, utilizador_id)
            self.session.commit()
            self.session.refresh(editado)
            return UtilizadorResponse.model_validate(editado)
        except Exception:
            self.session.rollback()
            raise

    def apagar_utilizador(self, utilizador_id: int) -> None:
        utilizador = self.repo.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise UtilizadorNaoEncontradoError("Não existe esse utilizador")
        try:
            self.repo.apagar_utilizador(utilizador_id)
            self.session.commit()
        except Exception:
            self.session.rollback()
            raise

    def atribuir_cargo_responsavel_equipa(self, utilizador_id: int, equipa_id: int, cargo: str = "responsavel_equipa") -> UtilizadorResponse:
        utilizador = self.repo.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise UtilizadorNaoEncontradoError("Não existe esse utilizador")

        try:
            utilizador_editado = self.repo.atribuir_cargo_responsavel_equipa(cargo, utilizador_id, equipa_id)
            self.session.commit()
            self.session.refresh(utilizador_editado)
            return UtilizadorResponse.model_validate(utilizador_editado)
        except Exception:
            self.session.rollback()
            raise

    def atribuir_cargo_admin(self, utilizador_id: int, cargo: str = "admin") -> UtilizadorResponse:
        utilizador = self.repo.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise UtilizadorNaoEncontradoError("Não existe esse utilizador")

        try:
            utilizador_editado = self.repo.atribuir_cargo_admin(cargo, utilizador_id)
            self.session.commit()
            self.session.refresh(utilizador_editado)
            return UtilizadorResponse.model_validate(utilizador_editado)
        except Exception:
            self.session.rollback()
            raise

    def atribuir_cargo_default_user(self, utilizador_id: int, cargo: str = "user") -> UtilizadorResponse:
        utilizador = self.repo.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise UtilizadorNaoEncontradoError("Não existe esse utilizador")

        try:
            utilizador_editado = self.repo.atribuir_cargo_default_user(cargo, utilizador_id)
            self.session.commit()
            self.session.refresh(utilizador_editado)
            return UtilizadorResponse.model_validate(utilizador_editado)
        except Exception:
            self.session.rollback()
            raise

    def refresh(self, refresh_token: str) -> TokenResponse:
        user_id = ler_token(refresh_token, "refresh")
        if self.repo.obter_utilizador_por_id(user_id) is None:
            raise TokenInvalidoError("Token invalido ou expirado")
        return self._tokens(user_id)

    def utilizador_do_token(self, access_token: str) -> UtilizadorResponse:
        user_id = ler_token(access_token, "access")
        user = self.repo.obter_utilizador_por_id(user_id)
        if user is None:
            raise TokenInvalidoError("Token invalido ou expirado")
        return UtilizadorResponse.model_validate(user)

    @staticmethod
    def _tokens(utilizador_id: int) -> TokenResponse:
        return TokenResponse(
            access_token=criar_token(utilizador_id, "access", timedelta(minutes=ACCESS_TOKEN_MINUTES)),
            refresh_token=criar_token(utilizador_id, "refresh", timedelta(days=REFRESH_TOKEN_DAYS))
        )