from abc import ABC

class Pessoa(ABC):
    def __init__(self, id: int, nome: str, idade: int, sexo: str):
        self.id = id
        self.nome = nome
        self.idade = idade
        self.sexo = sexo

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "idade": self.idade,
            "sexo": self.sexo
        }
