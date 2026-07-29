from services.base_service import BaseService


class DisciplinaService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Disciplina ---")
        nome = input("Nome: ").strip()
        try:
            carga = int(input("Carga horaria: "))
            periodo = int(input("Periodo: "))
        except ValueError:
            print("Valor invalido.")
            return
        try:
            id_dep = int(input("ID do departamento: "))
        except ValueError:
            print("ID invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Departamento WHERE id_departamento = %s", (id_dep,)):
            print("Departamento nao encontrado.")
            return
        query = "INSERT INTO Disciplina (nome, carga_horaria, periodo, id_departamento) VALUES (%s, %s, %s, %s)"
        self.db.execute_query(query, (nome, carga, periodo, id_dep), fetch=False)
        print("Disciplina cadastrada com sucesso!")

    def listar(self):
        print("\n--- Listar Disciplinas ---")
        rows = self.db.execute_query("""
            SELECT d.id_disciplina, d.nome, d.carga_horaria, d.periodo, dep.nome
            FROM Disciplina d JOIN Departamento dep ON d.id_departamento = dep.id_departamento
            ORDER BY d.id_disciplina
        """)
        if not rows:
            print("Nenhuma disciplina encontrada.")
            return
        for r in rows:
            print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:5d}h | Periodo: {r[3]:2d} | {r[4]:30s}")

    def buscar_por_id(self):
        print("\n--- Buscar Disciplina por ID ---")
        try:
            id_ = int(input("ID da disciplina: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("""
            SELECT d.*, dep.nome FROM Disciplina d
            JOIN Departamento dep ON d.id_departamento = dep.id_departamento
            WHERE d.id_disciplina = %s
        """, (id_,))
        if not row:
            print("Disciplina nao encontrada.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Nome: {r[1]}, Carga: {r[2]}h, Periodo: {r[3]}, Departamento: {r[5]}")

    def atualizar(self):
        print("\n--- Atualizar Disciplina ---")
        try:
            id_ = int(input("ID da disciplina: "))
        except ValueError:
            print("ID invalido.")
            return
        nome = input("Novo nome: ").strip()
        try:
            carga = int(input("Nova carga horaria: "))
            periodo = int(input("Novo periodo: "))
        except ValueError:
            print("Valor invalido.")
            return
        query = "UPDATE Disciplina SET nome = %s, carga_horaria = %s, periodo = %s WHERE id_disciplina = %s"
        self.db.execute_query(query, (nome, carga, periodo, id_), fetch=False)
        print("Disciplina atualizada com sucesso!")

    def excluir(self):
        print("\n--- Excluir Disciplina ---")
        try:
            id_ = int(input("ID da disciplina: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Disciplina WHERE id_disciplina = %s", (id_,), fetch=False)
        print("Disciplina excluida com sucesso!")
