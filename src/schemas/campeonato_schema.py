from pydantic import BaseModel, Field, ConfigDict


class CampeonatoSchema(BaseModel):
    nome: str
    numero_equipas: int = Field(ge=10)

class CampeonatoCreate(CampeonatoSchema):
    pass

class CampeonatoUpdate(CampeonatoSchema):
    nome: str | None = None
    numero_equipas: int | None = Field(default=None, ge=10)

class CampeonatoResponse(CampeonatoSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int