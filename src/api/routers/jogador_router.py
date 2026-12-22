from fastapi import APIRouter, status

from api.dependencies import AdminDep, JogadorServiceDep
from schemas.jogador_schema import JogadorCampoResponse, GuardaRedesResponse, JogadorCreate, JogadorUpdate

router = APIRouter(prefix="/jogadores", tags=["jogadores"])

@router.post("/novo", response_model=JogadorCampoResponse | GuardaRedesResponse, status_code=status.HTTP_201_CREATED)
def novo_jogador(_: AdminDep, dados: JogadorCreate, service: JogadorServiceDep) -> JogadorCampoResponse | GuardaRedesResponse:
    return service.novo_jogador(dados)

@router.patch("/editar", response_model=JogadorCampoResponse | GuardaRedesResponse, status_code=status.HTTP_200_OK)
def editar_jogador(_: AdminDep, dados: JogadorUpdate, jogador_nome: str, service: JogadorServiceDep) -> JogadorCampoResponse | GuardaRedesResponse:
    return service.editar_jogador(dados, jogador_nome)

@router.delete("/apagar", status_code=status.HTTP_204_NO_CONTENT)
def apagar_jogador(_: AdminDep, nome: str, service: JogadorServiceDep) -> None:
    return service.apagar_jogador(nome)

@router.get("/{jogador_nome}", response_model=JogadorCampoResponse | GuardaRedesResponse, status_code=status.HTTP_200_OK)
def ver_jogador(nome_jogador: str, service: JogadorServiceDep) -> JogadorCampoResponse | GuardaRedesResponse:
    return service.ver_jogador_por_nome(nome_jogador)