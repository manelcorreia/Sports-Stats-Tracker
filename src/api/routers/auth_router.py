from typing import Annotated

from fastapi import APIRouter, status, Depends
from fastapi.security import OAuth2PasswordRequestForm

from src.api.dependencies import AuthServiceDep, AdminDep, CurrentUser
from src.schemas.utilizador_schema import TokenResponse, UtilizadorResponse, UtilizadorCreate, UtilizadorUpdate, \
    RefreshRequest

router = APIRouter(prefix="/auth", tags=["auth"])

OAuthFormDep = Annotated[OAuth2PasswordRequestForm, Depends()]

@router.post("/registo", response_model=UtilizadorResponse, status_code=status.HTTP_201_CREATED)
def registo(novo: UtilizadorCreate, service: AuthServiceDep) -> UtilizadorResponse:
    return service.registar(novo)

@router.post("/login", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def login(form: OAuthFormDep, service: AuthServiceDep) -> TokenResponse:
    return service.login(form.username, form.password)

@router.patch("/editar_user", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def editar_user(utilizador: CurrentUser, update: UtilizadorUpdate, service: AuthServiceDep) -> UtilizadorResponse:
    return service.editar_utilizador(update, utilizador.id)

@router.delete("/apagar_user", status_code=status.HTTP_204_NO_CONTENT)
def apagar_user(utilizador: CurrentUser, service: AuthServiceDep) -> None:
    return service.apagar_utilizador(utilizador.id)

@router.patch("/atribuir_cargo_responsavel", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def atribuir_cargo_responsavel(_: AdminDep, utilizador_id: int, service: AuthServiceDep) -> UtilizadorResponse:
    return service.atribuir_cargo_responsavel_equipa(utilizador_id)

@router.patch("/atribuir_cargo_admin", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def atribuir_cargo_admin(_: AdminDep, utilizador_id: int, service: AuthServiceDep) ->UtilizadorResponse:
    return service.atribuir_cargo_admin(utilizador_id)

@router.patch("/atribuir_cargo_default", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def atribuir_cargo_default(_: AdminDep, utilizador_id: int, service: AuthServiceDep) -> UtilizadorResponse:
    return service.atribuir_cargo_default_user(utilizador_id)

@router.post("/refresh", response_model=TokenResponse, status_code=status.HTTP_200_OK)
def refresh(dados: RefreshRequest, service: AuthServiceDep) -> TokenResponse:
    return service.refresh(dados.refresh_token)

@router.get("/me", response_model=UtilizadorResponse, status_code=status.HTTP_200_OK)
def me(user: CurrentUser) -> UtilizadorResponse:
    return user