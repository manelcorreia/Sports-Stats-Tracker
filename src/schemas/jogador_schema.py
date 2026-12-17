from pydantic import BaseModel, Field, ConfigDict, field_validator


class JogadorSchema(BaseModel):
    nome: str = Field(min_length=3, max_length=120)
    numero: int = Field(gt=0, le=99)
    posicao: str = Field(min_length=5, max_length=50)
    equipa_id: int = Field(gt=0)

    @field_validator('nome')
    @classmethod
    def validar_nome(cls, valor: str) -> str:
        if any(l.isdigit() for l in valor):
            raise ValueError("Nome não pode ter dígitos")
        return valor

class JogadorCampoCreate(JogadorSchema):
    posicao: str = "jogador_campo"

class JogadorCampoUpdate(JogadorSchema):
    nome: str | None = Field(default=None, min_length=3, max_length=120)
    numero: int | None = Field(default=None, gt=0, le=99)
    equipa_id: int | None = Field(default=None, gt=0)
    azuis: int | None = Field(default=None, gt=0)
    amarelos: int | None = Field(default=None, gt=0)
    cinco_inicial: int | None = Field(default=None, gt=0)
    minutos: int | None = Field(default=None, gt=0)
    golos: int | None = Field(default=None, gt=0)
    assistencias: int | None = Field(default=None, gt=0)
    recuperacoes_bola: int | None = Field(default=None, gt=0)
    perdas_bola: int | None = Field(default=None, gt=0)
    plus_minus: int | None = Field(default=None, gt=0)
    faltas: int | None = Field(default=None, gt=0)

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

class GuardaRedesCreate(JogadorCampoCreate):
    posicao: str = "guarda_redes"

class GuardaRedesUpdate(JogadorSchema):
    nome: str | None = Field(default=None, min_length=3, max_length=120)
    numero: int | None = Field(default=None, gt=0, le=99)
    equipa_id: int | None = Field(default=None, gt=0)
    azuis: int | None = Field(default=None, gt=0)
    amarelos: int | None = Field(default=None, gt=0)
    cinco_inicial: int | None = Field(default=None, gt=0)
    minutos: int | None = Field(default=None, gt=0)
    defesas: int | None = Field(default=None, gt=0)
    golos_sofridos: int | None = Field(default=None, gt=0)
    bolas_paradas_defendidas: int | None = Field(default=None, gt=0)
    bolas_paradas_sofridas: int | None = Field(default=None, gt=0)

    @field_validator('nome')
    @classmethod
    def validar_nome(cls, valor: str | None) -> str | None:
        if valor is None:
            return None
        if any(l.isdigit() for l in valor):
            raise ValueError("Nome não pode ter dígitos")
        return valor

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