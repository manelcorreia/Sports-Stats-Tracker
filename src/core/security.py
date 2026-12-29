from datetime import timedelta, datetime, timezone

import jwt
from pwdlib import PasswordHash

from src.core.config import SECRET_KEY, ALGORITHM
from src.core.exceptions import TokenInvalidoError

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, password_hashed: str) -> bool:
    return password_hash.verify(password, password_hashed)

def criar_token(utilizador_id: int, tipo: str, validade: timedelta) -> str:
    agora = datetime.now(timezone.utc)
    payload = {
        "sub": str(utilizador_id),
        "type": tipo,
        "iat": agora,
        "exp": agora + validade
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def ler_token(token: str, tipo: str) -> int:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except jwt.InvalidTokenError:
        raise TokenInvalidoError("token invalido ou expirado")
    if payload["type"] != tipo:
        raise TokenInvalidoError("tipo de token invalido")
    return int(payload["sub"])