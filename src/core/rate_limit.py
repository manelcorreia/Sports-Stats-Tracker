import time
from collections import deque, defaultdict


class LimitadorTentativas:
    def __init__(self, maximo: int, janela_segundos: float):
        self.maximo = maximo
        self.janela = janela_segundos
        self._falhas: dict[str, deque[float]] = defaultdict(deque)

    def bloqueado(self, chave: str) -> bool:
        limite = time.monotonic() - self.janela
        fila = self._falhas[chave]
        while fila and fila[0] < limite:
            fila.popleft()
        return len(fila) >= self.maximo

    def registar_falha(self, chave: str) -> None:
        self._falhas[chave].append(time.monotonic())

    def limpar_falhas(self, chave: str) -> None:
        self._falhas.pop(chave, None)