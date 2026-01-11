from fastapi import APIRouter, HTTPException
from app.services.treino_service import TreinoService

router = APIRouter(prefix="/treinos", tags=["Treinos"])
service = TreinoService()


@router.post("/")
def criar_treino(
    nome: str,
    descricao: str,
    aluno_id: int | None = None,
    instrutor_id: int | None = None
):
    return service.criar_treino(
        nome=nome,
        descricao=descricao,
        aluno_id=aluno_id,
        instrutor_id=instrutor_id
    )


@router.get("/")
def listar_treinos():
    return service.listar_treinos()


@router.get("/{treino_id}")
def buscar_treino(treino_id: int):
    treino = service.buscar_por_id(treino_id)
    if not treino:
        raise HTTPException(status_code=404, detail="Treino não encontrado")
    return treino

@router.post("/aluno/{aluno_id}")
def aluno_cria_treino(aluno_id: int, nome: str, descricao: str):
    return service.criar_treino(
        nome=nome,
        descricao=descricao,
        aluno_id=aluno_id
    )


@router.post("/instrutor/{instrutor_id}/aluno/{aluno_id}")
def instrutor_cria_treino_para_aluno(
    instrutor_id: int,
    aluno_id: int,
    nome: str,
    descricao: str
):
    return service.criar_treino(
        nome=nome,
        descricao=descricao,
        aluno_id=aluno_id,
        instrutor_id=instrutor_id
    )
