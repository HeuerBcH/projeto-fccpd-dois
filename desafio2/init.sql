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
    ('João Silva', 'joao@email.com'),
    ('Maria Santos', 'maria@email.com'),
    ('Pedro Oliveira', 'pedro@email.com');

INSERT INTO log_operacoes (operacao, detalhes) VALUES
    ('INICIALIZACAO', 'Banco de dados inicializado com dados de exemplo');

