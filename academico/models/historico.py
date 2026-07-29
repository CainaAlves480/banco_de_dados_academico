class Historico:
    def __init__(self, id_historico=None, nota1=None, nota2=None, media=None, frequencia=None, situacao_final=None, id_matricula=None):
        self.id_historico = id_historico
        self.nota1 = nota1
        self.nota2 = nota2
        self.media = media
        self.frequencia = frequencia
        self.situacao_final = situacao_final
        self.id_matricula = id_matricula

    def __str__(self):
        return f"Historico {self.id_historico} - {self.situacao_final}"
