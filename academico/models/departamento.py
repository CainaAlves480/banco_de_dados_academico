class Departamento:
    def __init__(self, id_departamento=None, nome=None, sigla=None):
        self.id_departamento = id_departamento
        self.nome = nome
        self.sigla = sigla

    def __str__(self):
        return f"{self.id_departamento} - {self.nome} ({self.sigla})"
