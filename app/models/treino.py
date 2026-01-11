class Treino:
    def __init__(self, id: int, nome: str, aluno_id: int, instrutor_id: int, descricao: str):
        self.id = id
        self.nome = nome
        self.aluno_id = aluno_id
        self.instrutor_id = instrutor_id
        self.descricao = descricao
        self.avaliacao = None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nome": self.nome,
            "aluno_id": self.aluno_id,
            "instrutor_id": self.instrutor_id,
            "descricao": self.descricao,
            "avaliacao": self.avaliacao
        }
