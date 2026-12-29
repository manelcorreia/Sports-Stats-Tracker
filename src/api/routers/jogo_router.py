from fastapi import APIRouter, status

from src.api.dependencies import AdminOuResponsavelDep, JogoServiceDep, EstatisticaJogadorServiceDep
from src.schemas.estatistica_schema import EstatisticaResponse, EstatisticaUpdate, EstatisticaCreate
from src.schemas.jogo_schema import JogoResponse, JogoCreate, JogoUpdate

router = APIRouter(prefix="/jogos", tags=["jogos"])

@router.post("/novo", response_model=JogoResponse, status_code=status.HTTP_201_CREATED)
def novo_jogo(_: AdminOuResponsavelDep, dados: JogoCreate, service: JogoServiceDep) -> JogoResponse:
    return service.novo_jogo(dados)

@router.patch("/editar", response_model=JogoResponse, status_code=status.HTTP_200_OK)
def editar_jogo(_: AdminOuResponsavelDep, dados: JogoUpdate, jogo_id: int, service: JogoServiceDep) -> JogoResponse:
    return service.editar_jogo(dados, jogo_id)

@router.delete("/apagar", status_code=status.HTTP_204_NO_CONTENT)
def apagar_jogo(_: AdminOuResponsavelDep, jogo_id: int, service: JogoServiceDep) -> None:
    return service.apagar_jogo(jogo_id)

# Estatisticas de um jogador num jogo (correção para enganos)
@router.post("/{jogo_id}/jogadores/{jogador_id}/adicionar_estatisticas", response_model=EstatisticaResponse, status_code=status.HTTP_201_CREATED)
def adicionar_estatistica(_: AdminOuResponsavelDep, jogo_id: int, jogador_id: int, dados: EstatisticaCreate, service: EstatisticaJogadorServiceDep) -> EstatisticaResponse:
    return service.adicionar_estatistica(jogo_id, jogador_id, dados)

@router.patch("/{jogo_id}/jogadores/{jogador_id}/editar_estatisticas", response_model=EstatisticaResponse, status_code=status.HTTP_200_OK)
def editar_estatistica(_: AdminOuResponsavelDep, jogo_id: int, jogador_id: int, dados: EstatisticaUpdate, service: EstatisticaJogadorServiceDep) -> EstatisticaResponse:
    return service.editar_estatistica(jogo_id, jogador_id, dados)

@router.delete("/{jogo_id}/jogadores/{jogador_id}/apagar_estatisticas", status_code=status.HTTP_204_NO_CONTENT)
def apagar_estatistica(_: AdminOuResponsavelDep, jogo_id: int, jogador_id: int, service: EstatisticaJogadorServiceDep) -> None:
    return service.apagar_estatistica(jogo_id, jogador_id)