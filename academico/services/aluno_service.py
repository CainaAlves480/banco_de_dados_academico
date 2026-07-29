from services.base_service import BaseService


class AlunoService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Aluno ---")
        nome = input("Nome: ").strip()
        cpf = input("CPF (11 digitos): ").strip()
        data_nasc = input("Data de nascimento (AAAA-MM-DD): ").strip()
        email = input("Email: ").strip()
        telefone = input("Telefone: ").strip()
        try:
            id_curso = int(input("ID do curso: "))
        except ValueError:
            print("ID invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Curso WHERE id_curso = %s", (id_curso,)):
            print("Curso nao encontrado.")
            return
        query = "INSERT INTO Aluno (nome, cpf, data_nascimento, email, telefone, id_curso) VALUES (%s, %s, %s, %s, %s, %s)"
        self.db.execute_query(query, (nome, cpf, data_nasc, email, telefone, id_curso), fetch=False)
        print("Aluno cadastrado com sucesso!")

    def listar(self):
        print("\n--- Listar Alunos ---")
        rows = self.db.execute_query("""
            SELECT a.id_aluno, a.nome, a.cpf, a.email, c.nome
            FROM Aluno a JOIN Curso c ON a.id_curso = c.id_curso
            ORDER BY a.id_aluno
        """)
        if not rows:
            print("Nenhum aluno encontrado.")
            return
        for r in rows:
            print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:11s} | {r[3]:30s} | {r[4]:30s}")

    def buscar_por_id(self):
        print("\n--- Buscar Aluno por ID ---")
        try:
            id_ = int(input("ID do aluno: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("""
            SELECT a.*, c.nome FROM Aluno a
            JOIN Curso c ON a.id_curso = c.id_curso
            WHERE a.id_aluno = %s
        """, (id_,))
        if not row:
            print("Aluno nao encontrado.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Nome: {r[1]}, CPF: {r[2]}, Nasc: {r[3]}, Email: {r[4]}, Tel: {r[5]}, Curso: {r[7]}")

    def atualizar(self):
        print("\n--- Atualizar Aluno ---")
        try:
            id_ = int(input("ID do aluno: "))
        except ValueError:
            print("ID invalido.")
            return
        nome = input("Novo nome: ").strip()
        email = input("Novo email: ").strip()
        telefone = input("Novo telefone: ").strip()
        query = "UPDATE Aluno SET nome = %s, email = %s, telefone = %s WHERE id_aluno = %s"
        self.db.execute_query(query, (nome, email, telefone, id_), fetch=False)
        print("Aluno atualizado com sucesso!")

    def excluir(self):
        print("\n--- Excluir Aluno ---")
        try:
            id_ = int(input("ID do aluno: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Aluno WHERE id_aluno = %s", (id_,), fetch=False)
        print("Aluno excluido com sucesso!")
