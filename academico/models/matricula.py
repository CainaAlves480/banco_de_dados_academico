class Matricula:
    def __init__(self, id_matricula=None, data_matricula=None, situacao=None, id_aluno=None, id_turma=None):
        self.id_matricula = id_matricula
        self.data_matricula = data_matricula
        self.situacao = situacao
        self.id_aluno = id_aluno
        self.id_turma = id_turma

    def __str__(self):
        return f"Matricula {self.id_matricula} - {self.situacao}"
