from fastapi import APIRouter, HTTPException
from schemas.aluno import AlunoCreate, AlunoOut
from services.cursoservice import service
from fastapi import status

router = APIRouter(prefix="/alunos", tags=["alunos"])


@router.post("", response_model=AlunoOut, status_code=status.HTTP_201_CREATED)
def criar(payload: AlunoCreate):
    aluno = service.criar_aluno(
        nome_aluno=payload.nome_aluno,
        email_aluno=payload.email_aluno
    )
    return aluno

@router.get("/{codigo_aluno}", response_model=AlunoOut)
def get_aluno(codigo_aluno: int):
    aluno = service.obter_alunos(codigo_aluno)
    if aluno is None:
        raise HTTPException(status_code=404, detail="Aluno não encontrado")

    return aluno