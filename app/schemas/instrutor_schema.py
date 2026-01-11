from pydantic import BaseModel


class InstrutorSchema(BaseModel):
    id: int
    nome: str
    especialidade: str
