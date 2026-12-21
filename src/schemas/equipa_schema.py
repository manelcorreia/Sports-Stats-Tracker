from pydantic import BaseModel, Field, ConfigDict


class EquipaSchema(BaseModel):
    nome: str = Field(max_length=120, min_length=3)
    campeonato_id: int = Field(ge=0)

class EquipaCreate(EquipaSchema):
    pass

class EquipaUpdate(EquipaSchema):
    nome: str | None = Field(default=None, max_length=120, min_length=3)
    campeonato_id: int | None = Field(default=None, ge=0)
    # vitorias: int | None = Field(default=None, ge=0)
    # empates: int | None = Field(default=None, ge=0)
    # derrotas: int | None = Field(default=None, ge=0)
    # golos_marcados: int | None = Field(default=None, ge=0)
    # golos_sofridos: int | None = Field(default=None, ge=0)

class EquipaResponse(EquipaSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int
    vitorias: int
    empates: int
    derrotas: int
    golos_marcados: int
    golos_sofridos: int