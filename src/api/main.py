import uvicorn
from fastapi import FastAPI, Request
from starlette.responses import JSONResponse

from src.core.exceptions import UtilizadorNaoEncontradoError, NomeCampeonatoJaExisteError, CampeonatoNaoExisteError, \
    EquipaNaoExisteError, JogadorNaoExisteError, JogoNaoExisteError, EstatisticaNaoExisteError, \
    EstatisticaJaExisteError, JogadorNaoPertenceAoJogoError, AutenticacaoError, DemasiadasTentativasLogin
from src.api.routers.auth_router import router as auth_router
from src.api.routers.equipa_router import router as equipa_router
from src.api.routers.jogador_router import router as jogador_router
from src.api.routers.campeonato_router import router as campeonato_router

app = FastAPI(title="App de stats de campeonatos, equipas, jogadores e jogos de Hóquei")

app.include_router(auth_router)
app.include_router(equipa_router)
app.include_router(jogador_router)
app.include_router(campeonato_router)

@app.exception_handler(UtilizadorNaoEncontradoError)
async def utilizador_nao_encontrado(req: Request, exc: UtilizadorNaoEncontradoError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(NomeCampeonatoJaExisteError)
async def ja_existe_campeonato_com_esse_nome(req: Request, exc: NomeCampeonatoJaExisteError):
    return JSONResponse(status_code=409, content={"detalhes": str(exc)})

@app.exception_handler(CampeonatoNaoExisteError)
async def campeonato_nao_existe(req: Request, exc: CampeonatoNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(EquipaNaoExisteError)
async def equipa_nao_existe(req: Request, exc: EquipaNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(JogadorNaoExisteError)
async def jogador_nao_existe(req: Request, exc: JogadorNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(JogoNaoExisteError)
async def jogo_nao_existe(req: Request, exc: JogoNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(EstatisticaNaoExisteError)
async def estatistica_nao_existe(req: Request, exc: EstatisticaNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(EstatisticaJaExisteError)
async def estatistica_ja_existe(req: Request, exc: EstatisticaJaExisteError):
    return JSONResponse(status_code=409, content={"detalhes": str(exc)})

@app.exception_handler(JogadorNaoPertenceAoJogoError)
async def jogador_nao_pertence_ao_jogo(req: Request, exc: JogadorNaoPertenceAoJogoError):
    return JSONResponse(status_code=409, content={"detalhes": str(exc)})

@app.exception_handler(AutenticacaoError)
async def erro_de_autenticacao(req: Request, exc: AutenticacaoError):
    return JSONResponse(status_code=401, content={"detalhes": str(exc)})

@app.exception_handler(DemasiadasTentativasLogin)
async def login_bloqueado_por_demasiadas_tentativas(req: Request, exc: DemasiadasTentativasLogin):
    return JSONResponse(status_code=429, content={"detalhes": str(exc)})

@app.get("/")
def root():
    return {
        "status":"online",
        "mensagem":"api a funcionar corretamente",
        "docs": "/docs",
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)