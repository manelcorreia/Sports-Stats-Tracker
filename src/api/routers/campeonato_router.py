from fastapi import APIRouter, status

from src.api.dependencies import AdminDep, CampeonatoServiceDep
from src.schemas.campeonato_schema import CampeonatoResponse, CampeonatoCreate, CampeonatoUpdate

router = APIRouter(prefix="/campeonatos", tags=["campeonatos"])

@router.post("/novo", response_model=CampeonatoResponse, status_code=status.HTTP_201_CREATED)
def novo_campeonato(_: AdminDep, novo: CampeonatoCreate, service: CampeonatoServiceDep) -> CampeonatoResponse:
    return service.novo_campeonato(novo)

@router.patch("/editar_campeonato", response_model=CampeonatoResponse, status_code=status.HTTP_200_OK)
def editar_campeonato(_: AdminDep, campeonato_update: CampeonatoUpdate, campeonato_nome: str, service: CampeonatoServiceDep) -> CampeonatoResponse:
    return service.editar_campeonato(campeonato_update, campeonato_nome)

@router.delete("/apagar_campeonato", status_code=status.HTTP_204_NO_CONTENT)
def apagar_campeonato(_: AdminDep, campeonato_nome: str, service: CampeonatoServiceDep) -> None:
    return service.apagar_campeonato(campeonato_nome)

@router.get("/{campeonato_nome}", response_model=CampeonatoResponse, status_code=status.HTTP_200_OK)
def ver_campeonato(campeonato_nome: str, service: CampeonatoServiceDep) -> CampeonatoResponse:
    return service.ver_campeonato_por_nome(campeonato_nome)