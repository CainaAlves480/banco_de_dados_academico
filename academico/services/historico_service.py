from services.base_service import BaseService


class HistoricoService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Historico ---")
        try:
            nota1 = float(input("Nota 1: "))
            nota2 = float(input("Nota 2: "))
            frequencia = float(input("Frequencia (%): "))
            id_matricula = int(input("ID da matricula: "))
        except ValueError:
            print("Valor invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Matricula WHERE id_matricula = %s", (id_matricula,)):
            print("Matricula nao encontrada.")
            return
        media = round((nota1 + nota2) / 2, 2)
        situacao_final = "Aprovado" if media >= 7 and frequencia >= 75 else "Reprovado"
        query = """INSERT INTO Historico (nota1, nota2, media, frequencia, situacao_final, id_matricula)
                   VALUES (%s, %s, %s, %s, %s, %s)"""
        self.db.execute_query(query, (nota1, nota2, media, frequencia, situacao_final, id_matricula), fetch=False)
        print(f"Historico cadastrado! Media: {media}, Situacao: {situacao_final}")

    def listar(self):
        print("\n--- Listar Historicos ---")
        rows = self.db.execute_query("""
            SELECT h.id_historico, h.nota1, h.nota2, h.media, h.frequencia, h.situacao_final, m.id_matricula
            FROM Historico h JOIN Matricula m ON h.id_matricula = m.id_matricula
            ORDER BY h.id_historico
        """)
        if not rows:
            print("Nenhum historico encontrado.")
            return
        for r in rows:
            print(f"{r[0]:3d} | N1: {r[1]:5.2f} | N2: {r[2]:5.2f} | Media: {r[3]:5.2f} | Freq: {r[4]:5.2f}% | {r[5]:20s}")

    def buscar_por_id(self):
        print("\n--- Buscar Historico por ID ---")
        try:
            id_ = int(input("ID do historico: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("SELECT * FROM Historico WHERE id_historico = %s", (id_,))
        if not row:
            print("Historico nao encontrado.")
            return
        r = row[0]
        print(f"ID: {r[0]}, N1: {r[1]}, N2: {r[2]}, Media: {r[3]}, Frequencia: {r[4]}%, Situacao: {r[5]}")

    def atualizar(self):
        print("\n--- Atualizar Historico ---")
        try:
            id_ = int(input("ID do historico: "))
            nota1 = float(input("Nota 1: "))
            nota2 = float(input("Nota 2: "))
            frequencia = float(input("Frequencia (%): "))
        except ValueError:
            print("Valor invalido.")
            return
        media = round((nota1 + nota2) / 2, 2)
        situacao_final = "Aprovado" if media >= 7 and frequencia >= 75 else "Reprovado"
        query = "UPDATE Historico SET nota1 = %s, nota2 = %s, media = %s, frequencia = %s, situacao_final = %s WHERE id_historico = %s"
        self.db.execute_query(query, (nota1, nota2, media, frequencia, situacao_final, id_), fetch=False)
        print(f"Historico atualizado! Media: {media}, Situacao: {situacao_final}")

    def excluir(self):
        print("\n--- Excluir Historico ---")
        try:
            id_ = int(input("ID do historico: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Historico WHERE id_historico = %s", (id_,), fetch=False)
        print("Historico excluido com sucesso!")
