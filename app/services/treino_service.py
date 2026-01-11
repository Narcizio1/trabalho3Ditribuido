from app.schemas.treino_schema import TreinoSchema
from app.persistence.database import Database


class TreinoService:
    def criar_treino(self, nome, descricao, aluno_id=None, instrutor_id=None):
        db = Database.load()

        treino = TreinoSchema(
            id=db["counters"]["treino_id"],
            nome=nome,
            descricao=descricao,
            aluno_id=aluno_id,
            instrutor_id=instrutor_id
        )

        db["treinos"].append(treino.model_dump())
        db["counters"]["treino_id"] += 1

        if aluno_id:
            for aluno in db["alunos"]:
                if aluno["id"] == aluno_id:
                    aluno["treinos"].append(treino.id)

        Database.save(db)
        return treino

    def listar_treinos(self):
        return Database.load()["treinos"]

    def listar_por_aluno(self, aluno_id: int):
        return [
            t for t in Database.load()["treinos"]
            if t["aluno_id"] == aluno_id
        ]
    
    def buscar_por_id(self, treino_id: int):
        db = Database.load()
        for treino in db["treinos"]:
            if treino["id"] == treino_id:
                return treino
        return None
