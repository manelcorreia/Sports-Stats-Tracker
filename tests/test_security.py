from datetime import timedelta

import pytest

from src.core.exceptions import TokenInvalidoError
from src.core.security import criar_token, ler_token
from src.core.security import hash_password, verify_password

# password e hash
def test_hash_nao_guarda_password_em_claro():
    assert hash_password("Segredo123#") != "Segredo123#"

def test_password_incorreta_nao_aceite():
    hash_ = hash_password("Segredo123#")
    assert not verify_password("Segredo143#", hash_)

def test_password_certa_aceite():
    hash_ = hash_password("Segredo123#")
    assert verify_password("Segredo123#", hash_)

def test_mesma_password_hash_diferentes():
    assert hash_password("Segredo123#") != hash_password("Segredo123#")

# tokens
def test_token_devolve_id_utilizador():
    token = criar_token(84, "access", timedelta(minutes=5))
    assert ler_token(token, "access") == 84

def test_refresh_nao_serve_como_access_e_vice_versa():
    access = criar_token(84, "access", timedelta(minutes=5))
    refresh = criar_token(84, "refresh", timedelta(days=1))

    with pytest.raises(TokenInvalidoError):
        ler_token(access, "refresh")

    with pytest.raises(TokenInvalidoError):
        ler_token(refresh, "access")

def test_token_expirado_recusado():
    token = criar_token(84, "access", timedelta(seconds=-1))
    with pytest.raises(TokenInvalidoError):
        ler_token(token, "access")

def test_qualquer_texto_nao_e_token():
    with pytest.raises(TokenInvalidoError):
        ler_token("qualquer_texto", "access")

def test_token_adulterado_e_recusado():
    token = criar_token(84, "access", timedelta(minutes=5))
    adulterado = token[:-3] + ("AAA" if not token.endswith("AAA") else "BBB")

    with pytest.raises(TokenInvalidoError):
        ler_token(adulterado, "access")