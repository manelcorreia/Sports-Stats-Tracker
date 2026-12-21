from pydantic import BaseModel, Field, ConfigDict


class EstatisticaSchema(BaseModel):
    azuis: int = Field(default=0, ge=0)
    amarelos: int = Field(default=0, ge=0)
    cinco_inicial: int = Field(default=0, ge=0)
    minutos: int = Field(default=0, ge=0)
    golos: int = Field(default=0, ge=0)
    assistencias: int = Field(default=0, ge=0)
    recuperacoes_bola: int = Field(default=0, ge=0)
    perdas_bola: int = Field(default=0, ge=0)
    plus_minus: int = 0
    faltas: int = Field(default=0, ge=0)
    defesas: int = Field(default=0, ge=0)
    golos_sofridos: int = Field(default=0, ge=0)
    bolas_paradas_defendidas: int = Field(default=0, ge=0)
    bolas_paradas_sofridas: int = Field(default=0, ge=0)


class EstatisticaCreate(EstatisticaSchema):
    pass


class EstatisticaUpdate(BaseModel):
    azuis: int | None = Field(default=None, ge=0)
    amarelos: int | None = Field(default=None, ge=0)
    cinco_inicial: int | None = Field(default=None, ge=0)
    minutos: int | None = Field(default=None, ge=0)
    golos: int | None = Field(default=None, ge=0)
    assistencias: int | None = Field(default=None, ge=0)
    recuperacoes_bola: int | None = Field(default=None, ge=0)
    perdas_bola: int | None = Field(default=None, ge=0)
    plus_minus: int | None = None
    faltas: int | None = Field(default=None, ge=0)
    defesas: int | None = Field(default=None, ge=0)
    golos_sofridos: int | None = Field(default=None, ge=0)
    bolas_paradas_defendidas: int | None = Field(default=None, ge=0)
    bolas_paradas_sofridas: int | None = Field(default=None, ge=0)


class EstatisticaResponse(EstatisticaSchema):
    model_config = ConfigDict(from_attributes=True)

    jogo_id: int
    jogador_id: int

CAMPOS_ESTATISTICA = list(EstatisticaCreate().model_dump())