from pydantic import BaseModel
from typing import Optional


class TreinoSchema(BaseModel):
    id: int
    nome: str
    descricao: str
    aluno_id: Optional[int] = None
    instrutor_id: Optional[int] = None
