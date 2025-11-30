CREATE TABLE IF NOT EXISTS usuarios (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    criado_em TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS log_operacoes (
    id SERIAL PRIMARY KEY,
    operacao VARCHAR(50) NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    detalhes TEXT
);

INSERT INTO usuarios (nome, email) VALUES
    ('Carlos Eduardo', 'carlos.eduardo@sistema.com'),
    ('Amanda Rodrigues', 'amanda.rodrigues@sistema.com'),
    ('Thiago Barbosa', 'thiago.barbosa@sistema.com'),
    ('Beatriz Cunha', 'beatriz.cunha@sistema.com');

INSERT INTO log_operacoes (operacao, detalhes) VALUES
    ('INICIALIZACAO', 'Sistema iniciado - dados de teste carregados'),
    ('CRIACAO_USUARIOS', 'Usuarios iniciais cadastrados no banco');

