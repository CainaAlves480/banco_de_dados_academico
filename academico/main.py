import sys
from database import Database
from services.departamento_service import DepartamentoService
from services.curso_service import CursoService
from services.professor_service import ProfessorService
from services.aluno_service import AlunoService
from services.disciplina_service import DisciplinaService
from services.turma_service import TurmaService
from services.matricula_service import MatriculaService
from services.historico_service import HistoricoService


def exibir_menu_principal():
    print("""
==============================
SISTEMA ACADEMICO
==============================
1 - Departamentos
2 - Cursos
3 - Professores
4 - Alunos
5 - Disciplinas
6 - Turmas
7 - Matriculas
8 - Historico
9 - Relatorios
0 - Sair
""")


def exibir_submenu(nome):
    print(f"""
--- {nome} ---
1 - Cadastrar
2 - Listar
3 - Buscar por ID
4 - Atualizar
5 - Excluir
0 - Voltar
""")


def menu_crud(service, nome):
    while True:
        exibir_submenu(nome)
        opcao = input("Escolha uma opcao: ").strip()
        if opcao == "1":
            service.cadastrar()
        elif opcao == "2":
            service.listar()
        elif opcao == "3":
            service.buscar_por_id()
        elif opcao == "4":
            service.atualizar()
        elif opcao == "5":
            service.excluir()
        elif opcao == "0":
            break
        else:
            print("Opcao invalida!")


def menu_relatorios(db):
    while True:
        print("""
--- RELATORIOS ---
1  - Listar todos os alunos
2  - Listar alunos por curso
3  - Listar professores por departamento
4  - Listar disciplinas de um curso
5  - Listar turmas de um professor
6  - Mostrar o historico de um aluno
7  - Mostrar media das notas dos alunos
8  - Mostrar alunos aprovados
9  - Mostrar alunos reprovados
10 - Mostrar quantidade de alunos por curso
11 - Mostrar quantidade de alunos por departamento
0  - Voltar
""")
        opcao = input("Escolha uma opcao: ").strip()

        if opcao == "1":
            rows = db.execute_query("""
                SELECT a.id_aluno, a.nome, a.cpf, a.email, c.nome AS curso
                FROM Aluno a JOIN Curso c ON a.id_curso = c.id_curso
                ORDER BY a.id_aluno
            """)
            if not rows:
                print("Nenhum aluno encontrado.")
                continue
            print("\n--- Todos os Alunos ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:11s} | {r[3]:30s} | {r[4]:30s}")

        elif opcao == "2":
            cursos = db.execute_query("SELECT id_curso, nome FROM Curso ORDER BY id_curso")
            if not cursos:
                print("Nenhum curso cadastrado.")
                continue
            print("\nCursos disponiveis:")
            for c in cursos:
                print(f"{c[0]} - {c[1]}")
            try:
                id_curso = int(input("ID do curso: "))
            except ValueError:
                print("ID invalido.")
                continue
            rows = db.execute_query("""
                SELECT id_aluno, nome, cpf, email FROM Aluno WHERE id_curso = %s ORDER BY id_aluno
            """, (id_curso,))
            if not rows:
                print("Nenhum aluno nesse curso.")
                continue
            print(f"\n--- Alunos do Curso ID {id_curso} ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:11s} | {r[3]:30s}")

        elif opcao == "3":
            departamentos = db.execute_query("SELECT id_departamento, nome FROM Departamento ORDER BY id_departamento")
            if not departamentos:
                print("Nenhum departamento cadastrado.")
                continue
            print("\nDepartamentos disponiveis:")
            for d in departamentos:
                print(f"{d[0]} - {d[1]}")
            try:
                id_dep = int(input("ID do departamento: "))
            except ValueError:
                print("ID invalido.")
                continue
            rows = db.execute_query("""
                SELECT id_professor, nome, email, titulacao FROM Professor
                WHERE id_departamento = %s ORDER BY id_professor
            """, (id_dep,))
            if not rows:
                print("Nenhum professor nesse departamento.")
                continue
            print(f"\n--- Professores do Departamento ID {id_dep} ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:30s} | {r[3]:30s}")

        elif opcao == "4":
            cursos = db.execute_query("SELECT id_curso, nome FROM Curso ORDER BY id_curso")
            if not cursos:
                print("Nenhum curso cadastrado.")
                continue
            print("\nCursos disponiveis:")
            for c in cursos:
                print(f"{c[0]} - {c[1]}")
            try:
                id_curso = int(input("ID do curso: "))
            except ValueError:
                print("ID invalido.")
                continue
            rows = db.execute_query("""
                SELECT d.id_disciplina, d.nome, d.carga_horaria, d.periodo
                FROM Disciplina d
                JOIN Curso c ON d.id_departamento = c.id_departamento
                WHERE c.id_curso = %s ORDER BY d.id_disciplina
            """, (id_curso,))
            if not rows:
                print("Nenhuma disciplina para esse curso.")
                continue
            print(f"\n--- Disciplinas do Curso ID {id_curso} ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | {r[2]:5d}h | Periodo: {r[3]:2d}")

        elif opcao == "5":
            professores = db.execute_query("SELECT id_professor, nome FROM Professor ORDER BY id_professor")
            if not professores:
                print("Nenhum professor cadastrado.")
                continue
            print("\nProfessores disponiveis:")
            for p in professores:
                print(f"{p[0]} - {p[1]}")
            try:
                id_prof = int(input("ID do professor: "))
            except ValueError:
                print("ID invalido.")
                continue
            rows = db.execute_query("""
                SELECT t.id_turma, t.semestre, t.ano, t.horario, t.sala, d.nome AS disciplina
                FROM Turma t JOIN Disciplina d ON t.id_disciplina = d.id_disciplina
                WHERE t.id_professor = %s ORDER BY t.id_turma
            """, (id_prof,))
            if not rows:
                print("Nenhuma turma para esse professor.")
                continue
            print(f"\n--- Turmas do Professor ID {id_prof} ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:10s}/{r[2]:4d} | {r[3]:30s} | Sala: {r[4]:20s} | {r[5]:30s}")

        elif opcao == "6":
            try:
                id_aluno = int(input("ID do aluno: "))
            except ValueError:
                print("ID invalido.")
                continue
            rows = db.execute_query("""
                SELECT h.nota1, h.nota2, h.media, h.frequencia, h.situacao_final,
                       m.data_matricula, d.nome AS disciplina, t.semestre, t.ano
                FROM Historico h
                JOIN Matricula m ON h.id_matricula = m.id_matricula
                JOIN Turma t ON m.id_turma = t.id_turma
                JOIN Disciplina d ON t.id_disciplina = d.id_disciplina
                WHERE m.id_aluno = %s
                ORDER BY h.id_historico
            """, (id_aluno,))
            if not rows:
                print("Nenhum historico encontrado para esse aluno.")
                continue
            print(f"\n--- Historico do Aluno ID {id_aluno} ---")
            for r in rows:
                print(f"Disciplina: {r[6]:30s} | Turma: {r[7]}/{r[8]} | N1: {r[0]:5.2f} | N2: {r[1]:5.2f} | Media: {r[2]:5.2f} | Freq: {r[3]:5.2f}% | {r[4]}")

        elif opcao == "7":
            row = db.execute_query("""
                SELECT ROUND(AVG(h.media), 2) FROM Historico h
            """)
            if row and row[0][0]:
                print(f"\nMedia geral das notas dos alunos: {row[0][0]:.2f}")
            else:
                print("Nenhum dado disponivel.")

        elif opcao == "8":
            rows = db.execute_query("""
                SELECT a.id_aluno, a.nome, h.media, h.frequencia
                FROM Aluno a
                JOIN Matricula m ON a.id_aluno = m.id_aluno
                JOIN Historico h ON m.id_matricula = h.id_matricula
                WHERE h.situacao_final = 'Aprovado'
                ORDER BY a.id_aluno
            """)
            if not rows:
                print("Nenhum aluno aprovado encontrado.")
                continue
            print("\n--- Alunos Aprovados ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | Media: {r[2]:5.2f} | Frequencia: {r[3]:5.2f}%")

        elif opcao == "9":
            rows = db.execute_query("""
                SELECT a.id_aluno, a.nome, h.media, h.frequencia
                FROM Aluno a
                JOIN Matricula m ON a.id_aluno = m.id_aluno
                JOIN Historico h ON m.id_matricula = h.id_matricula
                WHERE h.situacao_final = 'Reprovado'
                ORDER BY a.id_aluno
            """)
            if not rows:
                print("Nenhum aluno reprovado encontrado.")
                continue
            print("\n--- Alunos Reprovados ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | Media: {r[2]:5.2f} | Frequencia: {r[3]:5.2f}%")

        elif opcao == "10":
            rows = db.execute_query("""
                SELECT c.id_curso, c.nome, COUNT(a.id_aluno) AS qtd
                FROM Curso c LEFT JOIN Aluno a ON c.id_curso = a.id_curso
                GROUP BY c.id_curso, c.nome ORDER BY c.id_curso
            """)
            if not rows:
                print("Nenhum dado disponivel.")
                continue
            print("\n--- Quantidade de Alunos por Curso ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | Alunos: {r[2]:3d}")

        elif opcao == "11":
            rows = db.execute_query("""
                SELECT d.id_departamento, d.nome, COUNT(a.id_aluno) AS qtd
                FROM Departamento d
                LEFT JOIN Curso c ON d.id_departamento = c.id_departamento
                LEFT JOIN Aluno a ON c.id_curso = a.id_curso
                GROUP BY d.id_departamento, d.nome ORDER BY d.id_departamento
            """)
            if not rows:
                print("Nenhum dado disponivel.")
                continue
            print("\n--- Quantidade de Alunos por Departamento ---")
            for r in rows:
                print(f"{r[0]:3d} | {r[1]:50s} | Alunos: {r[2]:3d}")

        elif opcao == "0":
            break
        else:
            print("Opcao invalida!")


def inicializar_banco(db):
    db.execute_ddl("sql/create_tables.sql")
    db.execute_ddl("sql/inserts.sql")


def main():
    db = Database()
    try:
        db.connect()
        inicializar_banco(db)

        departamento_service = DepartamentoService(db)
        curso_service = CursoService(db)
        professor_service = ProfessorService(db)
        aluno_service = AlunoService(db)
        disciplina_service = DisciplinaService(db)
        turma_service = TurmaService(db)
        matricula_service = MatriculaService(db)
        historico_service = HistoricoService(db)

        while True:
            exibir_menu_principal()
            opcao = input("Escolha uma opcao: ").strip()

            if opcao == "1":
                menu_crud(departamento_service, "Departamentos")
            elif opcao == "2":
                menu_crud(curso_service, "Cursos")
            elif opcao == "3":
                menu_crud(professor_service, "Professores")
            elif opcao == "4":
                menu_crud(aluno_service, "Alunos")
            elif opcao == "5":
                menu_crud(disciplina_service, "Disciplinas")
            elif opcao == "6":
                menu_crud(turma_service, "Turmas")
            elif opcao == "7":
                menu_crud(matricula_service, "Matriculas")
            elif opcao == "8":
                menu_crud(historico_service, "Historico")
            elif opcao == "9":
                menu_relatorios(db)
            elif opcao == "0":
                print("Saindo...")
                break
            else:
                print("Opcao invalida!")
    except Exception as e:
        print(f"Erro inesperado: {e}")
    finally:
        db.disconnect()


if __name__ == "__main__":
    main()
