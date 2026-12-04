from pydantic import BaseModel, ConfigDict, Field


class TutorResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    nome: str
    telefone: str


class PetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)

    id: int
    nome: str
    especie: str
    tutor_id: int = Field(serialization_alias="tutorId")