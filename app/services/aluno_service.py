from app.schemas.aluno_schema import AlunoSchema
from app.persistence.database import Database


class AlunoService:
    def criar_aluno(self, nome: str, idade: int) -> AlunoSchema:
        db = Database.load()

        aluno = AlunoSchema(
            id=db["counters"]["aluno_id"],
            nome=nome,
            idade=idade,
            treinos=[]
        )

        db["alunos"].append(aluno.model_dump())
        db["counters"]["aluno_id"] += 1
        Database.save(db)

        return aluno

    def listar_alunos(self):
        db = Database.load()
        return db["alunos"]

    def buscar_por_id(self, aluno_id: int):
        db = Database.load()
        return next((a for a in db["alunos"] if a["id"] == aluno_id), None)

    def vincular_treino(self, aluno_id: int, treino_id: int):
        db = Database.load()

        for aluno in db["alunos"]:
            if aluno["id"] == aluno_id:
                if treino_id not in aluno["treinos"]:
                    aluno["treinos"].append(treino_id)
                    Database.save(db)
                return aluno
        return None
