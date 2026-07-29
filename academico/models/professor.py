class Professor:
    def __init__(self, id_professor=None, nome=None, cpf=None, email=None, titulacao=None, id_departamento=None):
        self.id_professor = id_professor
        self.nome = nome
        self.cpf = cpf
        self.email = email
        self.titulacao = titulacao
        self.id_departamento = id_departamento

    def __str__(self):
        return f"{self.id_professor} - {self.nome} ({self.titulacao})"
