class Curso:
    def __init__(self, id_curso=None, nome=None, carga_horaria=None, turno=None, id_departamento=None):
        self.id_curso = id_curso
        self.nome = nome
        self.carga_horaria = carga_horaria
        self.turno = turno
        self.id_departamento = id_departamento

    def __str__(self):
        return f"{self.id_curso} - {self.nome}"
