from dataclasses import dataclass

@dataclass

class Curso:
    codigo_curso: int
    id_curso: int
    titulo_curso: str
    preco_curso: float
    tipo_curso: int
    desconto_percentual: float = 0.0

    def preco_final(self) -> float:
        if self.tipo_curso == 2:
            return float(self.preco_curso)
        if self.tipo_curso == 1:
            return float(self.preco_curso) * (1 - self.desconto_percentual / 100)

        return float(self.preco_curso)



