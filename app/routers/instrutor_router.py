from fastapi import APIRouter, HTTPException
from app.services.instrutor_service import InstrutorService

router = APIRouter(prefix="/instrutores", tags=["Instrutores"])
service = InstrutorService()


@router.post("/")
def criar_instrutor(nome: str, especialidade: str):
    return service.criar_instrutor(nome, especialidade)


@router.get("/")
def listar_instrutores():
    return service.listar_instrutores()


@router.get("/{instrutor_id}")
def buscar_instrutor(instrutor_id: int):
    instrutor = service.buscar_por_id(instrutor_id)
    if not instrutor:
        raise HTTPException(status_code=404, detail="Instrutor não encontrado")
    return instrutor
