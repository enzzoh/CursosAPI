from pydantic import BaseModel

class CursoCreate(BaseModel):
    id_curso: int
    titulo_curso: str
    preco_curso: float
    tipo_curso: int
    desconto_percentual: float = 0


class CursoOut(BaseModel):
    codigo_curso: int
    titulo_curso: str
    preco_curso: float
    tipo_curso: int
    desconto_percentual: float

class CursoUpdateValor(BaseModel):
    valor_curso: float