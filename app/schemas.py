from pydantic import BaseModel, ConfigDict, Field


class ClienteCreate(BaseModel):
    nombre: str
    telefono: str = Field(min_length=1, max_length=20)
    direccion: str


class ClienteRead(ClienteCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int
    activo: bool
