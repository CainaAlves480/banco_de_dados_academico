# Sistema Academico

Sistema de gestao academica para universidade, executado via terminal.

## Tecnologias

- Python 3.12+
- PostgreSQL
- psycopg2

## Instalacao

### 1. Instalar PostgreSQL

Baixe e instale o PostgreSQL em: https://www.postgresql.org/download/

Durante a instalacao, anote o usuario e senha do banco.

### 2. Criar o banco de dados

Abra o terminal do PostgreSQL (psql) ou use o pgAdmin e execute:

```sql
CREATE DATABASE academico;
```

### 3. Configurar acesso

Edite o arquivo `config.py` com suas credenciais do PostgreSQL:

```python
DB_CONFIG = {
    "dbname": "academico",
    "user": "postgres",
    "password": "suasenha",
    "host": "localhost",
    "port": "5432",
}
```

### 4. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 5. Executar

```bash
python main.py
```

## Como usar

Ao executar, o sistema cria automaticamente as tabelas e dados de teste.

Navegue pelo menu numerico:

- **1 a 8** - CRUD de cada entidade (Cadastrar, Listar, Buscar, Atualizar, Excluir)
- **9** - Relatorios pre-definidos
- **0** - Sair

## Estrutura

```
academico/
├── main.py              # Menu principal
├── database.py          # Conexao com PostgreSQL
├── config.py            # Configuracao do banco
├── models/              # Classes modelo
├── services/            # Logica de negocios (CRUD)
├── sql/                 # Scripts SQL
├── README.md
└── requirements.txt
```
