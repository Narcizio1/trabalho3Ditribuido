from fastapi import APIRouter, HTTPException
from app.services.aluno_service import AlunoService
from app.services.treino_service import TreinoService

router = APIRouter(prefix="/alunos", tags=["Alunos"])
service = AlunoService()

treino_service = TreinoService()

@router.post("/")
def criar_aluno(nome: str, idade: int):
    return service.criar_aluno(nome, idade)


@router.get("/")
def listar_alunos():
    return service.listar_alunos()


@router.get("/{aluno_id}")
def buscar_aluno(aluno_id: int):
    aluno = service.buscar_por_id(aluno_id)
    if not aluno:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")
    return aluno

@router.get("/{aluno_id}/treinos")
def listar_treinos_do_aluno(aluno_id: int):
    return treino_service.listar_por_aluno(aluno_id)