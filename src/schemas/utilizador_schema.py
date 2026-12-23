import string
from typing import Literal

from pydantic import BaseModel, EmailStr, Field, field_validator, ConfigDict


class UtilizadorCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=120)

    @field_validator('password')
    @classmethod
    def validar_password(cls, valor: str) -> str:
        if len(valor) < 8:
            raise ValueError('Password tem de ter pelo menos 8 caracteres')

        if len(valor) > 120:
            raise ValueError('Password tem de ter menos que 120 caracteres')

        if not any(l.isdigit() for l in valor):
            raise ValueError('Password tem de ser numeros')

        if not any(l.isupper() for l in valor):
            raise ValueError('Password tem de ter pelo menos 1 maíscula')

        if not any(l in string.punctuation for l in valor):
            raise ValueError('Password tem de ter pelo menos 1 caracter especiais')

        return valor

class UtilizadorUpdate(BaseModel):
    email: EmailStr | None = None
    password: str | None = Field(min_length=8, default=None)

    @field_validator('password')
    @classmethod
    def validar_password(cls, valor: str | None) -> str | None:
        if valor is None:
            return None

        if len(valor) < 8:
            raise ValueError('Password tem de ter pelo menos 8 caracteres')

        if len(valor) > 120:
            raise ValueError('Password tem de ter menos que 120 caracteres')

        if not any(l.isdigit() for l in valor):
            raise ValueError('Password tem de ser numeros')

        if not any(l.isupper() for l in valor):
            raise ValueError('Password tem de ter pelo menos 1 maíscula')

        if not any(l in string.punctuation for l in valor):
            raise ValueError('Password tem de ter pelo menos 1 caracter especiais')

        return valor

class UtilizadorComCargo(BaseModel):
    cargo: Literal["responsavel_equipa, admin, user"]
    equipa_id: int | None = None

class UtilizadorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    equipa_id: int

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = 'Bearer'

class RefreshRequest(BaseModel):
    refresh_token: str