# Desafio 2 - Volumes e Persistência

## Descrição

Este desafio demonstra a persistência de dados usando volumes Docker. Um container PostgreSQL armazena dados em um volume nomeado, garantindo que as informações permaneçam intactas mesmo após a remoção e recriação do container. Um segundo container lê e exibe esses dados persistidos.

## Decisões Técnicas

- **PostgreSQL 15**: Escolhido por ser um banco de dados robusto e amplamente usado
- **Volume Nomeado**: Permite persistência de dados independente do ciclo de vida do container
- **Healthcheck**: Garante que o leitor só execute quando o banco estiver pronto
- **Script de Inicialização**: `init.sql` é executado automaticamente na primeira inicialização

## Componentes

### Banco de Dados (PostgreSQL)
- Banco: `desafio2db`
- Usuário: `root`
- Senha: `root`
- Tabelas:
  - `usuarios`: Armazena informações de usuários
  - `log_operacoes`: Registra operações realizadas
- Dados iniciais inseridos via `init.sql`

### Container Leitor (reader.py)
- Script Python que conecta ao banco
- Lê e exibe dados dos usuários
- Mostra últimos logs de operações
- Aguarda o banco estar pronto antes de executar

## Estrutura de Arquivos

```
desafio2/
├── Dockerfile.db      
├── Dockerfile.reader    
├── init.sql      
├── reader.py         
├── docker-compose.yml     
└── README.md           
```

## Instruções de Execução

### Pré-requisitos
- Docker instalado
- Docker Compose instalado

### Passo a Passo

1. **Navegue até a pasta do desafio:**
   ```bash
   cd desafio2
   ```

2. **Execute os containers:**
   ```bash
   docker-compose up --build
   ```

3. **Observar os logs:**
   - O banco de dados será inicializado
   - O leitor conectará e exibirá os dados persistidos
   - Você verá os usuários e logs cadastrados

4. **Testar persistência - Primeira execução:**
   ```bash
   docker-compose up
   ```
   Anote alguns dados retornados.

5. **Parar e remover containers (mantendo o volume):**
   ```bash
   docker-compose down
   ```
   ⚠️ **Importante**: O comando `down` mantém os volumes. Para remover também os volumes, use `docker-compose down -v`.

6. **Verificar que o volume ainda existe:**
   ```bash
   docker volume ls
   ```
   Você verá `desafio2-db-data` na lista.

7. **Recriar os containers:**
   ```bash
   docker-compose up
   ```

8. **Confirmar persistência:**
   - Os dados permanecerão intactos!
   - Os mesmos usuários estarão presentes
   - Os logs anteriores ainda estarão disponíveis

## Demonstração da Persistência

### Primeira Execução
```
LEITURA DE DADOS - 2024-01-15 10:30:00
Total de usuários: 3

ID: 1
Nome: João Silva
Email: joao@email.com
Criado em: 2024-01-15 10:30:00
...
```

### Após Remover e Recriar Container
```
LEITURA DE DADOS - 2024-01-15 11:00:00
Total de usuários: 3

ID: 1
Nome: João Silva
Email: joao@email.com
Criado em: 2024-01-15 10:30:00  ← Mesmo timestamp!
...
```

## Comandos Úteis

### Inserir dados via terminal
```bash
docker exec -it desafio2-db psql -U root -d desafio2db
```

No prompt do PostgreSQL:
```sql
INSERT INTO usuarios (nome, email) VALUES ('Novo Usuário', 'novo@email.com');
SELECT * FROM usuarios;
\q
```

### Verificar o volume
```bash
# Listar volumes
docker volume ls

# Inspecionar volume específico
docker volume inspect desafio2-db-data

# Ver onde o volume está armazenado (Linux/Mac)
docker volume inspect desafio2-db-data | grep Mountpoint
```

### Conectar diretamente ao banco
```bash
docker exec -it desafio2-db psql -U root -d desafio2db
```

### Ver logs do banco
```bash
docker logs desafio2-db
```

## Teste Completo de Persistência

Execute este script para demonstrar a persistência:

```bash
# 1. Subir containers
docker-compose up -d

# 2. Inserir um novo registro
docker exec desafio2-db psql -U root -d desafio2db -c "INSERT INTO usuarios (nome, email) VALUES ('Teste Persistencia', 'teste@email.com');"

# 3. Verificar dados
docker exec desafio2-db psql -U root -d desafio2db -c "SELECT * FROM usuarios;"

# 4. Parar e remover containers (SEM remover volume)
docker-compose down

# 5. Recriar containers
docker-compose up -d

# 6. Verificar que os dados persistiram
docker exec desafio2-db psql -U root -d desafio2db -c "SELECT * FROM usuarios;"
```

O registro "Teste Persistencia" deve aparecer mesmo após a recriação!

## Limpeza

### Remover apenas containers (mantém dados)
```bash
docker-compose down
```

### Remover containers E volumes (remove dados)
```bash
docker-compose down -v
docker volume rm desafio2-db-data
```

## Explicação Técnica

### Volumes Docker

Volumes são o mecanismo preferido do Docker para persistir dados gerados por containers. Eles têm várias vantagens:

1. **Independente do ciclo de vida do container**: O volume existe mesmo após o container ser removido
2. **Backup e migração fáceis**: Volumes podem ser copiados e movidos
3. **Performance**: Volumes têm melhor performance que bind mounts para dados de banco
4. **Isolamento**: Dados ficam isolados do sistema de arquivos do host

### Como funciona neste desafio

1. O volume `desafio2-db-data` é criado na primeira execução
2. O PostgreSQL armazena todos os dados em `/var/lib/postgresql/data`
3. Este diretório está montado no volume nomeado
4. Quando o container é removido, o volume permanece intacto
5. Na recriação, o mesmo volume é montado novamente
6. O PostgreSQL encontra os dados existentes e continua normalmente

