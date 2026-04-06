from dataclasses import dataclass

@dataclass(frozen=True)
class Aluno:
    codigo_aluno: int
    nome_aluno: str
    email_aluno: str



