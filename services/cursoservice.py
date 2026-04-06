from domain.aluno import Aluno
from domain.curso import Curso
from repositories.memory import db

class CursoService:
    def criar_aluno(self, nome_aluno: str, email_aluno: str) -> Aluno:
        novo_codigo = max(db.alunos.keys()) + 1 if db.alunos else 1
        aluno = Aluno(codigo_aluno=novo_codigo, nome_aluno=nome_aluno, email_aluno=email_aluno)
        db.alunos[novo_codigo] = aluno

        return aluno


    def obter_alunos(self, codigo_aluno: int) -> Aluno | None:
        return db.alunos.get(codigo_aluno)

    def criar_curso(self, id_curso: int, titulo_curso: str, preco_curso: float, tipo_curso: int,
                    desconto_percentual: float) -> Curso:

        if tipo_curso == 1:
            preco_curso = 0.0

        novo_id = max(db.cursos.keys()) + 1 if db.cursos else 1
        curso = Curso(
            id_curso=novo_id,
            codigo_curso=novo_id,
            titulo_curso=titulo_curso,
            preco_curso=preco_curso,
            tipo_curso=tipo_curso,
            desconto_percentual=desconto_percentual
        )



        db.cursos[novo_id] = curso
        return curso

    def obter_curso(self, id_curso: int) -> Curso | None:
        return db.cursos.get(id_curso)

    def listar_cursos(self) -> list[Curso]:
        return db.cursos.values()

    def alterar_valor_curso(self, id_curso: int, valor_curso: float) -> bool:
        curso = self.obter_curso(id_curso)
        if not curso:
            return False
        curso.valor_curso = valor_curso
        return True






service = CursoService()
