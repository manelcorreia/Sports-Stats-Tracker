from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class JogoSchema(BaseModel):
    data: datetime
    golos_casa: int = Field(ge=0)
    golos_fora: int = Field(ge=0)
    campeonato_id: int = Field(ge=0)
    equipa_casa_id: int = Field(ge=0)
    equipa_fora_id: int = Field(ge=0)

class JogoCreate(JogoSchema):
    pass

class JogoUpdate(JogoSchema):
    data: datetime | None = None
    golos_casa: int | None = Field(default=None, ge=0)
    golos_fora: int | None = Field(default=None, ge=0)
    campeonato_id: int | None = Field(default=None, ge=0)
    equipa_casa_id: int | None = Field(default=None, ge=0)
    equipa_fora_id: int | None = Field(default=None, ge=0)

class JogoResponse(JogoSchema):
    model_config = ConfigDict(from_attributes=True)

    id: int