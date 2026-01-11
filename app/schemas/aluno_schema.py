from pydantic import BaseModel
from typing import List


class AlunoSchema(BaseModel):
    id: int
    nome: str
    idade: int
    treinos: List[int] = []  
