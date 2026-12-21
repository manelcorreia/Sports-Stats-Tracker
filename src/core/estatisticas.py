def ajustar_total(jogador, campo: str, diferenca: int) -> None:
    if hasattr(jogador, campo):
        setattr(jogador, campo, getattr(jogador, campo) + diferenca)