from app.models.pessoa import Pessoa

class Instrutor(Pessoa):
    def __init__(self, id: int, nome: str, idade: int, sexo: str, cref: str):
        super().__init__(id, nome, idade, sexo)
        self.cref = cref

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "cref": self.cref
        })
        return data
