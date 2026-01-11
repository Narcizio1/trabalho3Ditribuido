from fastapi import FastAPI

from app.routers.instrutor_router import router as instrutor_router
from app.routers.treino_router import router as treino_router
from app.routers.aluno_router import router as aluno_router

app = FastAPI(
    title="Sistema de Controle de Academia",
    description="API para gerenciamento de alunos, instrutores e treinos",
    version="1.0.0"
)

app.include_router(instrutor_router)
app.include_router(treino_router)
app.include_router(aluno_router)


@app.get("/")
def root():
    return {
        "mensagem": "API do Sistema de Controle de Academia ativa"
    }
