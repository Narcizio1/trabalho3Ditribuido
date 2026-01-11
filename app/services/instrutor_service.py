from app.schemas.instrutor_schema import InstrutorSchema
from app.persistence.database import Database


class InstrutorService:
    def criar_instrutor(self, nome: str, especialidade: str) -> InstrutorSchema:
        db = Database.load()

        instrutor = InstrutorSchema(
            id=db["counters"]["instrutor_id"],
            nome=nome,
            especialidade=especialidade
        )

        db["instrutores"].append(instrutor.model_dump())
        db["counters"]["instrutor_id"] += 1
        Database.save(db)

        return instrutor

    def listar_instrutores(self):
        return Database.load()["instrutores"]

    def buscar_por_id(self, instrutor_id: int):
        db = Database.load()
        return next((i for i in db["instrutores"] if i["id"] == instrutor_id), None)
