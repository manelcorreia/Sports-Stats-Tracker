from typing import Literal

from pydantic import BaseModel, Field, ConfigDict, field_validator


class JogadorSchema(BaseModel):
    nome: str = Field(min_length=3, max_length=120)
    numero: int = Field(gt=0, le=99)
    posicao: Literal["guarda_redes", "jogador_campo"]
    equipa_id: int = Field(ge=0)

    @field_validator('nome')
    @classmethod
    def validar_nome(cls, valor: str) -> str:
        if any(l.isdigit() for l in valor):
            raise ValueError("Nome não pode ter dígitos")
        return valor

class JogadorCreate(JogadorSchema):
    pass

class JogadorUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=3, max_length=120)
    numero: int | None = Field(default=None, gt=0, le=99)
    equipa_id: int | None = Field(default=None, ge=0)

    @field_validator('nome')
    @classmethod
    def validar_nome(cls, valor: str | None) -> str | None:
        if valor is None:
            return None
        if any(l.isdigit() for l in valor):
            raise ValueError("Nome não pode ter dígitos")
        return valor

class JogadorCampoResponse(JogadorSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    azuis: int
    amarelos: int
    cinco_inicial: int
    minutos: int
    golos: int
    assistencias: int
    recuperacoes_bola: int
    perdas_bola: int
    plus_minus: int
    faltas: int

class GuardaRedesResponse(JogadorSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    azuis: int
    amarelos: int
    cinco_inicial: int
    minutos: int
    defesas: int
    golos_sofridos: int
    bolas_paradas_defendidas: int
    bolas_paradas_sofridas: int

class JogadorResponse(JogadorSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    azuis: int
    amarelos: int
    cinco_inicial: int
    minutos: int