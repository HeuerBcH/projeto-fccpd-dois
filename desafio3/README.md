# Desafio 3 - Docker Compose Orquestrando Serviços

## Descrição

Este desafio demonstra a orquestração de múltiplos serviços dependentes usando Docker Compose. A aplicação consiste em três serviços interconectados: uma API web Flask, um banco de dados PostgreSQL e um cache Redis. O serviço web depende dos outros dois para funcionar corretamente.

## Decisões Técnicas

- **Flask**: Framework web leve e flexível para a API
- **PostgreSQL**: Banco de dados relacional robusto para armazenar produtos
- **Redis**: Cache em memória para melhorar performance das consultas
- **Healthchecks**: Garantem que os serviços estejam prontos antes de iniciar dependências
- **depends_on com conditions**: Controla a ordem de inicialização dos serviços
- **Variáveis de ambiente**: Facilita configuração e deploy em diferentes ambientes

## Componentes

### Serviço Web (Flask)
- API REST para gerenciamento de produtos
- Endpoints:
  - `GET /`: Informações da API
  - `GET /produtos`: Lista todos os produtos (com cache)
  - `GET /produtos/<id>`: Busca produto por ID (com cache)
  - `POST /produtos`: Cria novo produto (invalida cache)
  - `GET /health`: Health check de todos os serviços

### Serviço Database (PostgreSQL)
- Armazena dados de produtos persistentemente
- Tabela `produtos` com campos: id, nome, preco, estoque, criado_em
- Dados iniciais são criados automaticamente na primeira execução
- Volume persistente para garantir durabilidade dos dados

### Serviço Cache (Redis)
- Armazena resultados de consultas frequentes
- TTL (Time To Live) de 60 segundos
- Melhora performance ao evitar consultas repetidas ao banco
- Persistência habilitada com AOF (Append Only File)

## Estrutura de Arquivos

```
desafio3/
├── Dockerfile.web     
├── requirements.txt    
├── app.py      
├── docker-compose.yml 
└── README.md           
```

## Fluxos de Comunicação

### 1. Consulta de Produtos (com Cache)
```
Cliente → Web → Cache (hit) → Cliente
```

### 2. Criação de Produto
```
Cliente → Web → DB → Web → Cache (invalida) → Cliente
```

### 3. Health Check
```
Cliente → Web → DB (ping) → Web → Cache (ping) → Web → Cliente
```

## Instruções de Execução

### Pré-requisitos
- Docker instalado
- Docker Compose instalado

### Passo a Passo

1. **Navegue até a pasta do desafio:**
   ```bash
   cd desafio3
   ```

2. **Execute todos os serviços:**
   ```bash
   docker-compose up --build
   ```

3. **Aguardar inicialização:**
   - O PostgreSQL inicializa primeiro (healthcheck)
   - O Redis inicializa em seguida (healthcheck)
   - A aplicação web aguarda ambos estarem prontos
   - A inicialização completa leva cerca de 10-15 segundos

4. **Testar a API:**

   **Listar produtos:**
   ```bash
   curl http://localhost:5000/produtos
   ```

   **Buscar produto específico:**
   ```bash
   curl http://localhost:5000/produtos/1
   ```

   **Criar novo produto:**
   ```bash
   curl -X POST http://localhost:5000/produtos \
     -H "Content-Type: application/json" \
     -d '{"nome": "Monitor", "preco": 800.00, "estoque": 15}'
   ```

   **Health check:**
   ```bash
   curl http://localhost:5000/health
   ```

5. **Testar cache:**
   - Faça duas requisições seguidas para `/produtos`
   - A primeira retornará `"source": "database"`
   - A segunda retornará `"source": "cache"`

6. **Ver logs dos serviços:**
   ```bash
   docker-compose logs -f web  
   docker-compose logs -f db 
   docker-compose logs -f cache  
   ```

7. **Parar os serviços:**
   ```bash
   docker-compose down
   ```

8. **Parar e remover volumes (limpar dados):**
   ```bash
   docker-compose down -v
   ```

## Testes e Demonstrações

### Teste 1: Cache Funcionando

```bash
# Primeira requisição - vem do banco
curl http://localhost:5000/produtos | jq '.source'
# Resposta: "database"

# Segunda requisição (dentro de 60 segundos) - vem do cache
curl http://localhost:5000/produtos | jq '.source'
# Resposta: "cache"
```

### Teste 2: Cache Invalidado após POST

```bash
# Criar novo produto
curl -X POST http://localhost:5000/produtos \
  -H "Content-Type: application/json" \
  -d '{"nome": "SSD", "preco": 300.00, "estoque": 20}'

# Próxima requisição virá do banco (cache foi invalidado)
curl http://localhost:5000/produtos | jq '.source'
# Resposta: "database"
```

### Teste 3: Verificar Dependências

```bash
# Verificar que o web aguarda db e cache
docker-compose logs web | grep -i "waiting\|ready\|initialized"
```

### Teste 4: Health Check Completo

```bash
curl http://localhost:5000/health | jq
```

Resposta esperada:
```json
{
  "web": "ok",
  "database": "ok",
  "cache": "ok"
}
```

## Explicação da Configuração

### depends_on com condition
```yaml
depends_on:
  db:
    condition: service_healthy
  cache:
    condition: service_healthy
```

Isso garante que o serviço `web` só inicie após `db` e `cache` passarem nos healthchecks. Sem isso, o web poderia tentar conectar antes dos serviços estarem prontos.

### Healthchecks

**Banco de dados:**
```yaml
healthcheck:
  test: ["CMD-SHELL", "pg_isready -U admin -d desafio3db"]
  interval: 10s
  timeout: 5s
  retries: 5
```

**Cache:**
```yaml
healthcheck:
  test: ["CMD", "redis-cli", "ping"]
  interval: 10s
  timeout: 5s
  retries: 5
```

### Rede Interna

Todos os serviços estão na mesma rede `desafio3-network`, permitindo comunicação interna usando os nomes dos serviços:
- `web` acessa `db` via `db:5432`
- `web` acessa `cache` via `cache:6379`

### Variáveis de Ambiente

Podem ser configuradas via arquivo `.env` ou diretamente no `docker-compose.yml`:
```env
DB_NAME=desafio3db
DB_USER=admin
DB_PASSWORD=senha123
```

## Comandos Úteis

### Executar em background
```bash
docker-compose up -d
```

### Ver status dos serviços
```bash
docker-compose ps
```

### Reiniciar um serviço específico
```bash
docker-compose restart web
```

### Ver logs de todos os serviços
```bash
docker-compose logs -f
```

### Escalar serviços (exemplo: múltiplas instâncias web)
```bash
docker-compose up -d --scale web=3
```

### Executar comando em serviço específico
```bash
docker-compose exec web python -c "print('Hello')"
docker-compose exec db psql -U admin -d desafio3db
docker-compose exec cache redis-cli
```

## Limpeza

### Remover containers e volumes
```bash
docker-compose down -v
```

### Remover também imagens
```bash
docker-compose down -v --rmi all
```

## Dependências e Ordem de Inicialização

1. **Primeiro**: `db` e `cache` iniciam em paralelo (sem dependências)
2. **Segundo**: Cada um executa seu healthcheck
3. **Terceiro**: Quando ambos estão "healthy", `web` inicia
4. **Quarto**: `web` inicializa o banco e começa a servir requisições

Esta ordem é garantida pelo `depends_on` com `condition: service_healthy`, evitando erros de conexão durante a inicialização.

