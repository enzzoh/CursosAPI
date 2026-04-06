from fastapi import APIRouter, HTTPException, status

#curso.py
from schemas.curso import CursoCreate, CursoOut, CursoUpdateValor
from services.cursoservice import service

router = APIRouter(prefix="/cursos", tags=["Cursos"])

@router.post("", response_model=CursoOut, status_code=status.HTTP_201_CREATED)
def post_curso(payload: CursoCreate):
    curso = service.criar_curso(
        id_curso=0,
        titulo_curso=payload.titulo_curso,
        preco_curso=payload.preco_curso,
        tipo_curso=payload.tipo_curso,
        desconto_percentual=payload.desconto_percentual
    )
    return curso

@router.get("", response_model=list[CursoOut])
def get_cursos():
    return service.listar_cursos()


@router.get("/{id_curso}", response_model=CursoOut)
def get_curso_por_id(id_curso: int):
    curso = service.obter_curso(id_curso)
    if curso is None:
        raise HTTPException(status_code=404, detail="Curso não encontrado")
    return curso




@router.patch("/{id_curso}/valor")
def atualizar_valor_curso(id_curso: int, payload: CursoUpdateValor):

    sucesso = service.alterar_valor_curso(id_curso=id_curso, valor_curso=payload.valor_curso)

    if not sucesso:
        raise HTTPException(status_code=404, detail="Curso não encontrado para alteração")

    return {"mensagem": "Valor do curso atualizado com sucesso!"}