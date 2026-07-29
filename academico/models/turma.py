class Turma:
    def __init__(self, id_turma=None, semestre=None, ano=None, horario=None, sala=None, id_disciplina=None, id_professor=None):
        self.id_turma = id_turma
        self.semestre = semestre
        self.ano = ano
        self.horario = horario
        self.sala = sala
        self.id_disciplina = id_disciplina
        self.id_professor = id_professor

    def __str__(self):
        return f"{self.id_turma} - {self.semestre}/{self.ano}"
