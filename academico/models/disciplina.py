class Disciplina:
    def __init__(self, id_disciplina=None, nome=None, carga_horaria=None, periodo=None, id_departamento=None):
        self.id_disciplina = id_disciplina
        self.nome = nome
        self.carga_horaria = carga_horaria
        self.periodo = periodo
        self.id_departamento = id_departamento

    def __str__(self):
        return f"{self.id_disciplina} - {self.nome}"
