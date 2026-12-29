from sqlalchemy import select
from sqlalchemy.orm import Session

from src.models.utilizador_model import UtilizadorModel


class AuthRepository:
    def __init__(self, session: Session):
        self.session = session

    def obter_por_email(self, email: str) -> UtilizadorModel | None:
        comando = select(UtilizadorModel).where(UtilizadorModel.email == email)
        return self.session.scalars(comando).one_or_none()

    def novo_utilizador(self, email: str, password: str) -> UtilizadorModel:
        novo = UtilizadorModel(email=email, password_hash=password)
        self.session.add(novo)
        return novo

    def obter_utilizador_por_id(self, utilizador_id: int) -> UtilizadorModel | None:
        return self.session.get(UtilizadorModel, utilizador_id)

    def editar_utilizador(self, dados: dict, utilizador_id: int) -> UtilizadorModel:
        utilizador = self.obter_utilizador_por_id(utilizador_id)

        for chave, valor in dados.items():
            setattr(utilizador, chave, valor)

        return utilizador

    def apagar_utilizador(self, utilizador_id: int) -> None:
        utilizador = self.obter_utilizador_por_id(utilizador_id)
        self.session.delete(utilizador)

    def atribuir_cargo_responsavel_equipa(self, cargo: str, utilizador_id: int, equipa_id: int) -> UtilizadorModel:
        utilizador = self.obter_utilizador_por_id(utilizador_id)
        setattr(utilizador, "cargo", cargo)
        setattr(utilizador, "equipa_id", equipa_id)
        return utilizador

    def atribuir_cargo_admin(self, cargo: str, utilizador_id: int) -> UtilizadorModel:
        utilizador = self.obter_utilizador_por_id(utilizador_id)
        setattr(utilizador, "cargo", cargo)
        return utilizador

    def atribuir_cargo_default_user(self, cargo: str, utilizador_id: int) -> UtilizadorModel:
        utilizador = self.obter_utilizador_por_id(utilizador_id)
        setattr(utilizador, "cargo", cargo)
        return utilizador