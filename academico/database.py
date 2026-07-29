import locale
locale.setlocale(locale.LC_ALL, "Portuguese_Brazil.1252")
import psycopg2
from config import DB_CONFIG


class Database:
    def __init__(self):
        self.connection = None

    def connect(self):
        try:
            self.connection = psycopg2.connect(**DB_CONFIG)
            self.connection.autocommit = True
            print("Conectado ao banco de dados com sucesso.")
        except psycopg2.OperationalError as e:
            print(f"Erro ao conectar ao banco de dados: {e}")
            raise

    def disconnect(self):
        if self.connection and not self.connection.closed:
            self.connection.close()
            print("Conexao encerrada.")

    def execute_query(self, query, params=None, fetch=True):
        try:
            with self.connection.cursor() as cur:
                cur.execute(query, params)
                if fetch and cur.description:
                    return cur.fetchall()
                return None
        except psycopg2.Error as e:
            print(f"Erro ao executar consulta: {e}")
            return None

    def execute_ddl(self, sql_file_path):
        try:
            with open(sql_file_path, "r", encoding="latin-1") as f:
                sql = f.read()
            with self.connection.cursor() as cur:
                cur.execute(sql)
            print(f"Script {sql_file_path} executado com sucesso.")
        except (psycopg2.Error, FileNotFoundError) as e:
            print(f"Erro ao executar DDL: {e}")
