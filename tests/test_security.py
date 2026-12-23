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