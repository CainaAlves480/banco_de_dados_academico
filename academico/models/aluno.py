class Aluno:
    def __init__(self, id_aluno=None, nome=None, cpf=None, data_nascimento=None, email=None, telefone=None, id_curso=None):
        self.id_aluno = id_aluno
        self.nome = nome
        self.cpf = cpf
        self.data_nascimento = data_nascimento
        self.email = email
        self.telefone = telefone
        self.id_curso = id_curso

    def __str__(self):
        return f"{self.id_aluno} - {self.nome}"
