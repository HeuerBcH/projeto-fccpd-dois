# Desafio 2 - Volumes e Persistência

## Descrição da Solução

Implementação de persistência de dados usando volumes Docker. Um container PostgreSQL armazena informações em volume nomeado, mantendo os dados intactos mesmo após remoção e recriação do container. Um container leitor demonstra a persistência acessando os dados armazenados.

## Arquitetura e Decisões Técnicas

### Volume Nomeado
Utilização de volume Docker (`desafio2-db-data`) que persiste independentemente do ciclo de vida dos containers, garantindo durabilidade dos dados.

### Healthcheck e Dependências
Healthcheck no PostgreSQL garante que o container leitor só inicie quando o banco estiver pronto para aceitar conexões.

### Inicialização Automática
Script `init.sql` executado automaticamente na primeira inicialização, criando tabelas e inserindo dados de exemplo.

## Funcionamento

### Container PostgreSQL
- **Banco de dados**: desafio2db
- **Tabelas**: usuarios e log_operacoes
- **Volume**: Dados armazenados em `desafio2-db-data`
- **Inicialização**: Script SQL cria estrutura e insere dados iniciais

### Container Leitor
- **Função**: Conecta ao banco e exibe dados persistidos
- **Retry Logic**: Aguarda banco estar disponível antes de conectar
- **Demonstração**: Mostra usuários e logs armazenados

## Estrutura do Projeto

```
desafio2/
├── init.sql               # Script de inicialização do banco
├── reader.py              # Aplicação leitora Python
├── Dockerfile.db          # Imagem do PostgreSQL
├── Dockerfile.reader      # Imagem do leitor
├── docker-compose.yml     # Orquestração dos containers
└── README.md              # Esta documentação
```

## Instruções de Execução Passo a Passo

### 1. Iniciar os Containers

```bash
cd desafio2
docker-compose up --build
```

### 2. Observar Inicialização

Após iniciar, você verá:
- PostgreSQL criando banco e tabelas
- Dados iniciais sendo inseridos
- Leitor conectando e exibindo informações

### 3. Testar Persistência

**Parar containers (mantém volume):**
```bash
docker-compose down
```

**Verificar volume ainda existe:**
```bash
docker volume ls | grep desafio2-db-data
```

**Recriar containers:**
```bash
docker-compose up
```

**Resultado:** Dados permanecem intactos, com mesmos timestamps da primeira execução.

## Demonstração de Logs

### Saída do Leitor
```
=== LEITURA DE DADOS ===
Horário: 2024-01-15 10:30:00

Usuários cadastrados: 4

ID: 1 | Nome: Carlos Eduardo
Email: carlos.eduardo@sistema.com
Criado em: 2024-01-15 10:30:00

[...]

Logs de operações:
- INICIALIZACAO: Sistema iniciado - dados de teste carregados
- CRIACAO_USUARIOS: Usuarios iniciais cadastrados no banco
```

### Após Recriar Container
```
=== LEITURA DE DADOS ===
Horário: 2024-01-15 11:15:00  ← Novo horário de leitura

Usuários cadastrados: 4

ID: 1 | Nome: Carlos Eduardo
Email: carlos.eduardo@sistema.com
Criado em: 2024-01-15 10:30:00  ← Timestamp original mantido!
```

## Explicação Técnica

### Como Funciona a Persistência

1. **Criação do Volume**: Docker cria volume `desafio2-db-data` na primeira execução
2. **Montagem**: PostgreSQL armazena dados em `/var/lib/postgresql/data`, montado no volume
3. **Remoção do Container**: Volume permanece intacto mesmo após `docker-compose down`
4. **Recriação**: Ao recriar containers, mesmo volume é montado novamente
5. **Continuidade**: PostgreSQL encontra dados existentes e continua de onde parou

### Vantagens dos Volumes Docker

- **Independência**: Volume existe independente do container
- **Performance**: Melhor desempenho que bind mounts
- **Portabilidade**: Fácil backup e migração
- **Isolamento**: Dados separados do sistema host

## Testes de Validação

### Teste 1: Inserir Dados Manualmente
```bash
docker exec desafio2-db psql -U root -d desafio2db -c "INSERT INTO usuarios (nome, email) VALUES ('Teste Manual', 'teste@sistema.com');"
```

### Teste 2: Verificar Persistência
```bash
docker-compose down
docker-compose up -d
docker exec desafio2-db psql -U root -d desafio2db -c "SELECT * FROM usuarios;"
```

### Teste 3: Inspecionar Volume
```bash
docker volume inspect desafio2-db-data
```

