from app.models.pessoa import Pessoa

class Aluno(Pessoa):
    def __init__(self, id: int, nome: str, idade: int, sexo: str):
        super().__init__(id, nome, idade, sexo)
        self.treinos = []  # lista de IDs de treinos

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            "treinos": self.treinos
        })
        return data
