from services.base_service import BaseService


class ProfessorService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Professor ---")
        nome = input("Nome: ").strip()
        cpf = input("CPF (11 digitos): ").strip()
        email = input("Email: ").strip()
        titulacao = input("Titulacao: ").strip()
        try:
            id_dep = int(input("ID do departamento: "))
        except ValueError:
            print("ID invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Departamento WHERE id_departamento = %s", (id_dep,)):
            print("Departamento nao encontrado.")
            return
        query = "INSERT INTO Professor (nome, cpf, email, titulacao, id_departamento) VALUES (%s, %s, %s, %s, %s)"
        self.db.execute_query(query, (nome, cpf, email, titulacao, id_dep), fetch=False)
        print("Professor cadastrado com sucesso!")

    def listar(self):
        print("\n--- Listar Professores ---")
        rows = self.db.execute_query("""
            SELECT p.id_professor, p.nome, p.cpf, p.email, p.titulacao, d.nome
            FROM Professor p JOIN Departamento d ON p.id_departamento = d.id_departamento
            ORDER BY p.id_professor
        """)
        if not rows:
            print("Nenhum professor encontrado.")
            return
        for r in rows:
            print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:11s} | {r[4]:30s} | {r[5]:30s}")

    def buscar_por_id(self):
        print("\n--- Buscar Professor por ID ---")
        try:
            id_ = int(input("ID do professor: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("""
            SELECT p.*, d.nome FROM Professor p
            JOIN Departamento d ON p.id_departamento = d.id_departamento
            WHERE p.id_professor = %s
        """, (id_,))
        if not row:
            print("Professor nao encontrado.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Nome: {r[1]}, CPF: {r[2]}, Email: {r[3]}, Titulacao: {r[4]}, Departamento: {r[6]}")

    def atualizar(self):
        print("\n--- Atualizar Professor ---")
        try:
            id_ = int(input("ID do professor: "))
        except ValueError:
            print("ID invalido.")
            return
        nome = input("Novo nome: ").strip()
        email = input("Novo email: ").strip()
        titulacao = input("Nova titulacao: ").strip()
        query = "UPDATE Professor SET nome = %s, email = %s, titulacao = %s WHERE id_professor = %s"
        self.db.execute_query(query, (nome, email, titulacao, id_), fetch=False)
        print("Professor atualizado com sucesso!")

    def excluir(self):
        print("\n--- Excluir Professor ---")
        try:
            id_ = int(input("ID do professor: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Professor WHERE id_professor = %s", (id_,), fetch=False)
        print("Professor excluido com sucesso!")
