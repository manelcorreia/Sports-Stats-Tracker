from fastapi import APIRouter, status, Query

from src.api.dependencies import AdminDep, JogadorServiceDep
from src.schemas.jogador_schema import JogadorCampoResponse, GuardaRedesResponse, JogadorCreate, JogadorUpdate, \
    JogadorResponse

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

@router.get("/melhores_marcadores", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def melhores_marcadores(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.jogadores_com_mais_golos()

@router.get("/melhores_assistentes", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def melhores_assistentes(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.jogadores_com_mais_assistencias()

@router.get("/lista_melhores_marcadores", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def lista_melhores_marcadores(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[JogadorCampoResponse]:
    return service.lista_x_melhores_marcadores(limite)

@router.get("/lista_melhores_assistentes", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def lista_melhores_assistentes(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[JogadorCampoResponse]:
    return service.lista_x_melhores_assistentes(limite)

@router.get("/melhores_recuperadores_bola", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def melhores_recuperadores_bola(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.jogador_com_mais_recuperacoes_bola()

@router.get("/jogadores_menos_perdas_bola", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def jogadores_com_menos_perdas_bola(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.jogador_com_menos_perdas_bola()

@router.get("/lista_jogadores_mais_recuperacoes_bola", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def lista_jogadores_com_mais_recuperacoes_bola(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[JogadorCampoResponse]:
    return service.lista_jogadores_mais_recuperacoes(limite)

@router.get("/lista_jogadores_menos_perdas_bola", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def lista_jogadores_com_menos_perdas_bola(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[JogadorCampoResponse]:
    return service.lista_jogadores_menos_perdas(limite)

@router.get("/melhor_plus_minus", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def jogador_com_melhor_plus_minus(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.jogador_com_melhor_plus_minus()

@router.get("/menos_faltas", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def jogador_com_menos_faltas(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.jogador_com_menos_faltas()

@router.get("/lista_{limite}_jogadores_melhor_plus_minus", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def lista_x_com_melhor_plus_minus(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[JogadorCampoResponse]:
    return service.lista_com_x_jogadores_com_melhor_plus_minus(limite)

@router.get("/lista_{limite}_jogadores_menos_faltas", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def lista_x_com_menos_faltas(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[JogadorCampoResponse]:
    return service.lista_com_x_jogadores_com_menos_faltas(limite)

@router.get("/guarda_redes_mais_defesas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def guarda_redes_mais_defesas(service: JogadorServiceDep) -> list[GuardaRedesResponse]:
    return service.guarda_redes_com_mais_defesas()

@router.get("/guarda_redes_menos_defesas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def guarda_redes_menos_golos_sofridos(service: JogadorServiceDep) -> list[GuardaRedesResponse]:
    return service.guarda_redes_com_menos_golos_sofridos()

@router.get("/guarda_redes_mais_bolas_paradas_defendidas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def guarda_redes_mais_bolas_paradas_defendidas(service: JogadorServiceDep) -> list[GuardaRedesResponse]:
    return service.guarda_redes_com_mais_bolas_paradas_defendidas()

@router.get("/guarda_redes_menos_bolas_paradas_sofridas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def guarda_redes_menos_bolas_paradas_sofridas(service: JogadorServiceDep) -> list[GuardaRedesResponse]:
    return service.guarda_redes_com_menos_bolas_paradas_sofridas()

@router.get("/lista_{limite}_guarda_redes_mais_defesas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def lista_x_guarda_redes_mais_defesas(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[GuardaRedesResponse]:
    return service.lista_x_guarda_redes_com_mais_defesas(limite)

@router.get("/lista_{limite}_guarda_redes_menos_golos_sofridos", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def lista_x_guarda_redes_menos_sofridos(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[GuardaRedesResponse]:
    return service.lista_x_guarda_redes_com_menos_golos_sofridos(limite)

@router.get("/lista_{limite}_guarda_redes_mais_bolas_paradas_defendidas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def lista_x_guarda_redes_mais_bolas_paradas_defendidas(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[GuardaRedesResponse]:
    return service.lista_x_guarda_redes_com_mais_bolas_paradas_defendidas(limite)

@router.get("/lista_{limite}_guarda_redes_menos_bolas_paradas_sofridas", response_model=list[GuardaRedesResponse], status_code=status.HTTP_200_OK)
def lista_x_guarda_redes_menos_bolas_paradas_sofridas(service: JogadorServiceDep, limite: int = Query(default=10, ge=1, le=100, description="Número máximo de jogadores a devolver")) -> list[GuardaRedesResponse]:
    return service.lista_x_guarda_redes_com_menos_bolas_paradas_sofridas(limite)

@router.get("/mais_minutos", response_model=list[JogadorResponse], status_code=status.HTTP_200_OK)
def ver_jogador_mais_minutos(service: JogadorServiceDep) -> list[JogadorResponse]:
    return service.ver_jogador_com_mais_minutos()

@router.get("/de_campo/mais_minutos", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def ver_jogador_campo_mais_minutos(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.ver_jogador_campo_com_mais_minutos()

@router.get("/menos_azuis", response_model=list[JogadorResponse], status_code=status.HTTP_200_OK)
def ver_jogador_menos_azuis(service: JogadorServiceDep) -> list[JogadorResponse]:
    return service.ver_jogador_com_menos_azuis()

@router.get("/de_campo/menos_azuis", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def ver_jogador_campo_menos_azuis(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.ver_jogador_campo_com_menos_azuis()

@router.get("/menos_amarelos", response_model=list[JogadorResponse], status_code=status.HTTP_200_OK)
def ver_jogador_menos_amarelos(service: JogadorServiceDep) -> list[JogadorResponse]:
    return service.ver_jogador_com_menos_amarelos()

@router.get("/de_campo/menos_amarelos", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def ver_jogador_campo_menos_amarelos(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.ver_jogador_campo_com_menos_amarelos()

@router.get("/mais_5_inicial", response_model=list[JogadorResponse], status_code=status.HTTP_200_OK)
def ver_jogador_mais_5_inicial(service: JogadorServiceDep) -> list[JogadorResponse]:
    return service.ver_jogador_com_mais_5_iniciais()

@router.get("/de_campo/mais_5_inicial", response_model=list[JogadorCampoResponse], status_code=status.HTTP_200_OK)
def ver_jogador_campo_mais_5_inicial(service: JogadorServiceDep) -> list[JogadorCampoResponse]:
    return service.ver_jogador_campo_com_mais_5_iniciais()