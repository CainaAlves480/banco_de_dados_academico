from services.base_service import BaseService


class CursoService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Curso ---")
        nome = input("Nome: ").strip()
        try:
            carga = int(input("Carga horaria: "))
        except ValueError:
            print("Carga horaria invalida.")
            return
        turno = input("Turno: ").strip()
        try:
            id_dep = int(input("ID do departamento: "))
        except ValueError:
            print("ID invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Departamento WHERE id_departamento = %s", (id_dep,)):
            print("Departamento nao encontrado.")
            return
        query = "INSERT INTO Curso (nome, carga_horaria, turno, id_departamento) VALUES (%s, %s, %s, %s)"
        self.db.execute_query(query, (nome, carga, turno, id_dep), fetch=False)
        print("Curso cadastrado com sucesso!")

    def listar(self):
        print("\n--- Listar Cursos ---")
        rows = self.db.execute_query("""
            SELECT c.id_curso, c.nome, c.carga_horaria, c.turno, d.nome
            FROM Curso c JOIN Departamento d ON c.id_departamento = d.id_departamento
            ORDER BY c.id_curso
        """)
        if not rows:
            print("Nenhum curso encontrado.")
            return
        for r in rows:
            print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:5d}h | {r[3]:15s} | {r[4]:30s}")

    def buscar_por_id(self):
        print("\n--- Buscar Curso por ID ---")
        try:
            id_ = int(input("ID do curso: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("""
            SELECT c.*, d.nome FROM Curso c
            JOIN Departamento d ON c.id_departamento = d.id_departamento
            WHERE c.id_curso = %s
        """, (id_,))
        if not row:
            print("Curso nao encontrado.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Nome: {r[1]}, Carga: {r[2]}h, Turno: {r[3]}, Departamento: {r[5]}")

    def atualizar(self):
        print("\n--- Atualizar Curso ---")
        try:
            id_ = int(input("ID do curso: "))
        except ValueError:
            print("ID invalido.")
            return
        nome = input("Novo nome: ").strip()
        try:
            carga = int(input("Nova carga horaria: "))
        except ValueError:
            print("Carga horaria invalida.")
            return
        turno = input("Novo turno: ").strip()
        query = "UPDATE Curso SET nome = %s, carga_horaria = %s, turno = %s WHERE id_curso = %s"
        self.db.execute_query(query, (nome, carga, turno, id_), fetch=False)
        print("Curso atualizado com sucesso!")

    def excluir(self):
        print("\n--- Excluir Curso ---")
        try:
            id_ = int(input("ID do curso: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Curso WHERE id_curso = %s", (id_,), fetch=False)
        print("Curso excluido com sucesso!")
