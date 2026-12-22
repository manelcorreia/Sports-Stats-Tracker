import uvicorn
from fastapi import FastAPI, Request
from starlette.responses import JSONResponse

from core.exceptions import UtilizadorNaoEncontradoError, NomeCampeonatoJaExisteError, CampeonatoNaoExisteError, \
    EquipaNaoExisteError, JogadorNaoExisteError, JogoNaoExisteError, EstatisticaNaoExisteError, \
    EstatisticaJaExisteError, JogadorNaoPertenceAoJogoError, AutenticacaoError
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
def utilizador_nao_encontrado(req: Request, exc: UtilizadorNaoEncontradoError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(NomeCampeonatoJaExisteError)
def ja_existe_campeonato_com_esse_nome(req: Request, exc: NomeCampeonatoJaExisteError):
    return JSONResponse(status_code=409, content={"detalhes": str(exc)})

@app.exception_handler(CampeonatoNaoExisteError)
def campeonato_nao_existe(req: Request, exc: CampeonatoNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(EquipaNaoExisteError)
def equipa_nao_existe(req: Request, exc: EquipaNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(JogadorNaoExisteError)
def jogador_nao_existe(req: Request, exc: JogadorNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(JogoNaoExisteError)
def jogo_nao_existe(req: Request, exc: JogoNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(EstatisticaNaoExisteError)
def estatistica_nao_existe(req: Request, exc: EstatisticaNaoExisteError):
    return JSONResponse(status_code=404, content={"detalhes": str(exc)})

@app.exception_handler(EstatisticaJaExisteError)
def estatistica_ja_existe(req: Request, exc: EstatisticaJaExisteError):
    return JSONResponse(status_code=409, content={"detalhes": str(exc)})

@app.exception_handler(JogadorNaoPertenceAoJogoError)
def jogador_nao_pertence_ao_jogo(req: Request, exc: JogadorNaoPertenceAoJogoError):
    return JSONResponse(status_code=409, content={"detalhes": str(exc)})

@app.exception_handler(AutenticacaoError)
def erro_de_autenticacao(req: Request, exc: AutenticacaoError):
    return JSONResponse(status_code=401, content={"detalhes": str(exc)})


@app.get("/")
def root():
    return {
        "status":"online",
        "mensagem":"api a funcionar corretamente",
        "docs": "/docs",
    }

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)