CREATE TABLE IF NOT EXISTS Departamento (
    id_departamento SERIAL PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    sigla CHAR(10) NOT NULL
);

CREATE TABLE IF NOT EXISTS Curso (
    id_curso SERIAL PRIMARY KEY,
    nome VARCHAR(80) NOT NULL,
    carga_horaria INT NOT NULL,
    turno VARCHAR(15) NOT NULL,
    id_departamento INT NOT NULL,
    FOREIGN KEY (id_departamento) REFERENCES Departamento(id_departamento)
);

CREATE TABLE IF NOT EXISTS Professor (
    id_professor SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf CHAR(11) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL,
    titulacao VARCHAR(50) NOT NULL,
    id_departamento INT NOT NULL,
    FOREIGN KEY (id_departamento) REFERENCES Departamento(id_departamento)
);

CREATE TABLE IF NOT EXISTS Aluno (
    id_aluno SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf CHAR(11) NOT NULL UNIQUE,
    data_nascimento DATE NOT NULL,
    email VARCHAR(100) NOT NULL,
    telefone VARCHAR(15),
    id_curso INT NOT NULL,
    FOREIGN KEY (id_curso) REFERENCES Curso(id_curso)
);

CREATE TABLE IF NOT EXISTS Disciplina (
    id_disciplina SERIAL PRIMARY KEY,
    nome VARCHAR(80) NOT NULL,
    carga_horaria INT NOT NULL,
    periodo INT NOT NULL,
    id_departamento INT NOT NULL,
    FOREIGN KEY (id_departamento) REFERENCES Departamento(id_departamento)
);

CREATE TABLE IF NOT EXISTS Turma (
    id_turma SERIAL PRIMARY KEY,
    semestre VARCHAR(10) NOT NULL,
    ano INT NOT NULL,
    horario VARCHAR(30) NOT NULL,
    sala VARCHAR(20) NOT NULL,
    id_disciplina INT NOT NULL,
    id_professor INT NOT NULL,
    FOREIGN KEY (id_disciplina) REFERENCES Disciplina(id_disciplina),
    FOREIGN KEY (id_professor) REFERENCES Professor(id_professor)
);

CREATE TABLE IF NOT EXISTS Matricula (
    id_matricula SERIAL PRIMARY KEY,
    data_matricula DATE NOT NULL,
    situacao VARCHAR(20) NOT NULL,
    id_aluno INT NOT NULL,
    id_turma INT NOT NULL,
    FOREIGN KEY (id_aluno) REFERENCES Aluno(id_aluno),
    FOREIGN KEY (id_turma) REFERENCES Turma(id_turma)
);

CREATE TABLE IF NOT EXISTS Historico (
    id_historico SERIAL PRIMARY KEY,
    nota1 DECIMAL(4,2),
    nota2 DECIMAL(4,2),
    media DECIMAL(4,2),
    frequencia DECIMAL(5,2),
    situacao_final VARCHAR(20),
    id_matricula INT NOT NULL UNIQUE,
    FOREIGN KEY (id_matricula) REFERENCES Matricula(id_matricula)
);
