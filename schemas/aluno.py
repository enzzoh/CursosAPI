from pydantic import BaseModel
from pydantic import BaseModel, EmailStr

class AlunoCreate(BaseModel):
    codigo_aluno: int
    nome_aluno: str
    email_aluno: EmailStr

class AlunoOut(BaseModel):
    codigo_aluno: int
    nome_aluno: str
    email_aluno: EmailStr