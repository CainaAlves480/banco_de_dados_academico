from services.base_service import BaseService


class DepartamentoService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Departamento ---")
        nome = input("Nome: ").strip()
        sigla = input("Sigla: ").strip()[:10]
        query = "INSERT INTO Departamento (nome, sigla) VALUES (%s, %s)"
        self.db.execute_query(query, (nome, sigla), fetch=False)
        print("Departamento cadastrado com sucesso!")

    def listar(self):
        print("\n--- Listar Departamentos ---")
        rows = self.db.execute_query("SELECT * FROM Departamento ORDER BY id_departamento")
        if not rows:
            print("Nenhum departamento encontrado.")
            return
        for r in rows:
            print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:10s}")

    def buscar_por_id(self):
        print("\n--- Buscar Departamento por ID ---")
        try:
            id_ = int(input("ID do departamento: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("SELECT * FROM Departamento WHERE id_departamento = %s", (id_,))
        if not row:
            print("Departamento nao encontrado.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Nome: {r[1]}, Sigla: {r[2]}")

    def atualizar(self):
        print("\n--- Atualizar Departamento ---")
        try:
            id_ = int(input("ID do departamento: "))
        except ValueError:
            print("ID invalido.")
            return
        nome = input("Novo nome: ").strip()
        sigla = input("Nova sigla: ").strip()[:10]
        query = "UPDATE Departamento SET nome = %s, sigla = %s WHERE id_departamento = %s"
        self.db.execute_query(query, (nome, sigla, id_), fetch=False)
        print("Departamento atualizado com sucesso!")

    def excluir(self):
        print("\n--- Excluir Departamento ---")
        try:
            id_ = int(input("ID do departamento: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Departamento WHERE id_departamento = %s", (id_,), fetch=False)
        print("Departamento excluido com sucesso!")
