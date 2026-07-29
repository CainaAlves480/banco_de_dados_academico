from services.base_service import BaseService


class TurmaService(BaseService):
    def cadastrar(self):
        print("\n--- Cadastrar Turma ---")
        semestre = input("Semestre (ex: 2025.1): ").strip()
        try:
            ano = int(input("Ano: "))
        except ValueError:
            print("Ano invalido.")
            return
        horario = input("Horario: ").strip()
        sala = input("Sala: ").strip()
        try:
            id_disc = int(input("ID da disciplina: "))
            id_prof = int(input("ID do professor: "))
        except ValueError:
            print("ID invalido.")
            return
        if not self.db.execute_query("SELECT 1 FROM Disciplina WHERE id_disciplina = %s", (id_disc,)):
            print("Disciplina nao encontrada.")
            return
        if not self.db.execute_query("SELECT 1 FROM Professor WHERE id_professor = %s", (id_prof,)):
            print("Professor nao encontrado.")
            return
        query = "INSERT INTO Turma (semestre, ano, horario, sala, id_disciplina, id_professor) VALUES (%s, %s, %s, %s, %s, %s)"
        self.db.execute_query(query, (semestre, ano, horario, sala, id_disc, id_prof), fetch=False)
        print("Turma cadastrada com sucesso!")

    def listar(self):
        print("\n--- Listar Turmas ---")
        rows = self.db.execute_query("""
            SELECT t.id_turma, t.semestre, t.ano, t.horario, t.sala,
                   d.nome AS disciplina, p.nome AS professor
            FROM Turma t
            JOIN Disciplina d ON t.id_disciplina = d.id_disciplina
            JOIN Professor p ON t.id_professor = p.id_professor
            ORDER BY t.id_turma
        """)
        if not rows:
            print("Nenhuma turma encontrada.")
            return
        for r in rows:
            print(f"{r[0]:3d} | {r[1]:10s}/{r[2]:4d} | {r[3]:30s} | Sala: {r[4]:20s} | {r[5]:30s} | {r[6]:30s}")

    def buscar_por_id(self):
        print("\n--- Buscar Turma por ID ---")
        try:
            id_ = int(input("ID da turma: "))
        except ValueError:
            print("ID invalido.")
            return
        row = self.db.execute_query("""
            SELECT t.*, d.nome AS disc_nome, p.nome AS prof_nome
            FROM Turma t
            JOIN Disciplina d ON t.id_disciplina = d.id_disciplina
            JOIN Professor p ON t.id_professor = p.id_professor
            WHERE t.id_turma = %s
        """, (id_,))
        if not row:
            print("Turma nao encontrada.")
            return
        r = row[0]
        print(f"ID: {r[0]}, Semestre: {r[1]}/{r[2]}, Horario: {r[3]}, Sala: {r[4]}, Disciplina: {r[7]}, Professor: {r[8]}")

    def atualizar(self):
        print("\n--- Atualizar Turma ---")
        try:
            id_ = int(input("ID da turma: "))
        except ValueError:
            print("ID invalido.")
            return
        horario = input("Novo horario: ").strip()
        sala = input("Nova sala: ").strip()
        query = "UPDATE Turma SET horario = %s, sala = %s WHERE id_turma = %s"
        self.db.execute_query(query, (horario, sala, id_), fetch=False)
        print("Turma atualizada com sucesso!")

    def excluir(self):
        print("\n--- Excluir Turma ---")
        try:
            id_ = int(input("ID da turma: "))
        except ValueError:
            print("ID invalido.")
            return
        self.db.execute_query("DELETE FROM Turma WHERE id_turma = %s", (id_,), fetch=False)
        print("Turma excluida com sucesso!")
