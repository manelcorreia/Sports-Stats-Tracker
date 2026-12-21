from sqlalchemy.orm import Session

from core.exceptions import CredenciaisInvalidas, UtilizadorNaoEncontradoError
from core.security import hash_password
from repositories.auth_repository import AuthRepository
from schemas.utilizador_schema import UtilizadorCreate, UtilizadorResponse, UtilizadorUpdate


class AuthService:
    def __init__(self, session: Session, repo: AuthRepository):
        self.session = session
        self.repo = repo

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

    def atribuir_cargo_responsavel_equipa(self, utilizador_id: int, cargo: str = "responsavel_equipa") -> UtilizadorResponse:
        utilizador = self.repo.obter_utilizador_por_id(utilizador_id)
        if utilizador is None:
            raise UtilizadorNaoEncontradoError("Não existe esse utilizador")

        try:
            utilizador_editado = self.repo.atribuir_cargo_responsavel_equipa(cargo, utilizador_id)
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
        utilizador = self.repo.obter_utilizador_por_id(cargo)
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