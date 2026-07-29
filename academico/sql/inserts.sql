INSERT INTO Departamento (nome, sigla) VALUES
('Tecnologia da Informacao', 'TI'),
('Administracao', 'ADM'),
('Engenharia', 'ENG')
ON CONFLICT DO NOTHING;

INSERT INTO Curso (nome, carga_horaria, turno, id_departamento) VALUES
('ADS', 2400, 'Noturno', 1),
('Administracao', 2800, 'Matutino', 2),
('Engenharia Civil', 3600, 'Integral', 3)
ON CONFLICT DO NOTHING;

INSERT INTO Professor (nome, cpf, email, titulacao, id_departamento) VALUES
('Carlos Silva', '11111111111', 'carlos@universidade.edu', 'Doutor', 1),
('Ana Souza', '22222222222', 'ana@universidade.edu', 'Mestre', 2)
ON CONFLICT DO NOTHING;

INSERT INTO Aluno (nome, cpf, data_nascimento, email, telefone, id_curso) VALUES
('Joao Pereira', '33333333333', '2003-05-10', 'joao@email.com', '11999999999', 1),
('Maria Oliveira', '44444444444', '2004-08-22', 'maria@email.com', '11988888888', 2),
('Pedro Santos', '55555555555', '2002-01-15', 'pedro@email.com', '11977777777', 1),
('Lucas Costa', '66666666666', '2003-11-30', 'lucas@email.com', '11966666666', 3)
ON CONFLICT DO NOTHING;

INSERT INTO Disciplina (nome, carga_horaria, periodo, id_departamento) VALUES
('Programacao I', 80, 1, 1),
('Banco de Dados', 80, 2, 1),
('Calculo I', 60, 1, 3)
ON CONFLICT DO NOTHING;

INSERT INTO Turma (semestre, ano, horario, sala, id_disciplina, id_professor) VALUES
('2025.1', 2025, 'Segunda 19h-22h', 'Lab 01', 1, 1),
('2025.1', 2025, 'Terca 19h-22h', 'Lab 02', 2, 1),
('2025.1', 2025, 'Quarta 08h-11h', 'Sala 03', 3, 2)
ON CONFLICT DO NOTHING;

INSERT INTO Matricula (data_matricula, situacao, id_aluno, id_turma) VALUES
('2025-02-10', 'Ativa', 1, 1),
('2025-02-10', 'Ativa', 1, 2),
('2025-02-10', 'Ativa', 2, 3),
('2025-02-10', 'Ativa', 3, 1)
ON CONFLICT DO NOTHING;

INSERT INTO Historico (nota1, nota2, media, frequencia, situacao_final, id_matricula) VALUES
(8.5, 9.0, 8.75, 90.00, 'Aprovado', 1),
(6.0, 5.5, 5.75, 80.00, 'Reprovado', 2),
(7.0, 8.0, 7.50, 85.00, 'Aprovado', 3),
(4.0, 5.0, 4.50, 60.00, 'Reprovado', 4)
ON CONFLICT DO NOTHING;
