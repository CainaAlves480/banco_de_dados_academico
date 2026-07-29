from services.base_service import BaseService


class MatriculaService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Matricula ---")
        data = input("Data da matricula (AAAA-MM-DD): ").strip()
        situacao = input("Situacao (Ativa/Trancada/Cancelada): ").strip()
        try:
            id_aluno = int(input("ID do aluno: "))
            id_turma = int(input("ID da turma: "))
        except ValueError:
            print("ID invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Aluno WHERE id_aluno = %s", (id_aluno,)):
            print("Aluno nao encontrado.")
            return
        if not self.db.execute_query("SELECT 1 FROM Turma WHERE id_turma = %s", (id_turma,)):
            print("Turma nao encontrada.")
            return
        query = "INSERT INTO Matricula (data_matricula, situacao, id_aluno, id_turma) VALUES (%s, %s, %s, %s)"
        self.db.execute_query(query, (data, situacao, id_aluno, id_turma), fetch=False)
        print("Matricula cadastrada com sucesso!")

    def listar(self):
        print("\n--- Listar Matriculas ---")
        rows = self.db.execute_query("""
            SELECT m.id_matricula, m.data_matricula, m.situacao, a.nome AS aluno, t.id_turma
            FROM Matricula m
            JOIN Aluno a ON m.id_aluno = a.id_aluno
            JOIN Turma t ON m.id_turma = t.id_turma
            ORDER BY m.id_matricula
        """)
        if not rows:
            print("Nenhuma matricula encontrada.")
            return
        for r in rows:
            print(f"{r[0]:3d} | Data: {r[1]} | {r[2]:20s} | Aluno: {r[3]:30s} | Turma ID: {r[4]:3d}")

    def buscar_por_id(self):
        print("\n--- Buscar Matricula por ID ---")
        try:
            id_ = int(input("ID da matricula: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("""
            SELECT m.*, a.nome, t.semestre, t.ano
            FROM Matricula m
            JOIN Aluno a ON m.id_aluno = a.id_aluno
            JOIN Turma t ON m.id_turma = t.id_turma
            WHERE m.id_matricula = %s
        """, (id_,))
        if not row:
            print("Matricula nao encontrada.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Data: {r[1]}, Situacao: {r[2]}, Aluno: {r[5]}, Turma: {r[6]}/{r[7]}")

    def atualizar(self):
        print("\n--- Atualizar Matricula ---")
        try:
            id_ = int(input("ID da matricula: "))
        except ValueError:
            print("ID invalido.")
            return
        situacao = input("Nova situacao (Ativa/Trancada/Cancelada): ").strip()
        query = "UPDATE Matricula SET situacao = %s WHERE id_matricula = %s"
        self.db.execute_query(query, (situacao, id_), fetch=False)
        print("Matricula atualizada com sucesso!")

    def excluir(self):
        print("\n--- Excluir Matricula ---")
        try:
            id_ = int(input("ID da matricula: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Matricula WHERE id_matricula = %s", (id_,), fetch=False)
        print("Matricula excluida com sucesso!")
