from fastapi import APIRouter, status

from src.api.dependencies import AdminDep, EquipaServiceDep, AdminOuResponsavelDep, CurrentUser
from src.schemas.equipa_schema import EquipaResponse, EquipaCreate, EquipaUpdate

router = APIRouter(prefix="/equipas", tags=["equipas"])

@router.post("/nova", response_model=EquipaResponse, status_code=status.HTTP_201_CREATED)
def nova_equipa(_: AdminDep, nova: EquipaCreate, service: EquipaServiceDep) -> EquipaResponse:
    return service.nova_equipa(nova)

@router.patch("/editar_equipa", response_model=EquipaResponse, status_code=status.HTTP_200_OK)
def editar_equipa(_: AdminOuResponsavelDep, user: CurrentUser, dados: EquipaUpdate, nome_equipa: str, service: EquipaServiceDep) -> EquipaResponse:
    return service.editar_equipa(user, dados, nome_equipa)

@router.delete("/apagar_equipa", status_code=status.HTTP_204_NO_CONTENT)
def apagar_equipa(_: AdminDep, equipa_nome: str, service: EquipaServiceDep) -> None:
    return service.apagar_equipa(equipa_nome)

@router.get("/{equipa_nome", response_model=EquipaResponse, status_code=status.HTTP_200_OK)
def ver_equipa(equipa_nome: str, service: EquipaServiceDep) -> EquipaResponse:
    return service.ver_equipa_por_nome(equipa_nome)