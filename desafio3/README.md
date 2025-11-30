# Desafio 3 - Orquestração de Múltiplos Serviços

## Descrição da Solução

Implementação de sistema multi-camadas utilizando Docker Compose para coordenar três serviços integrados: aplicação web em Flask, sistema de armazenamento PostgreSQL e camada de cache Redis. A arquitetura estabelece dependências explícitas entre componentes para garantir ordem correta de inicialização.

## Arquitetura e Decisões Técnicas

### Orquestração com depends_on
Utilização de `depends_on` com `condition: service_healthy` garante que a API só inicie após banco e cache estarem prontos, evitando erros de conexão.

### Sistema de Cache
Redis armazena resultados de consultas por 60 segundos, reduzindo carga no banco. Cache é invalidado automaticamente após criação de novos produtos.

### Healthchecks
Healthchecks em PostgreSQL e Redis garantem disponibilidade antes de iniciar serviços dependentes.

## Arquitetura e Escolhas Técnicas

### Framework Web
Flask foi selecionado pela sua leveza e simplicidade, adequado para construir APIs REST sem overhead desnecessário.

### Camada de Persistência
PostgreSQL gerencia o armazenamento permanente dos dados de produtos, oferecendo confiabilidade e suporte transacional.

### Sistema de Cache
Redis atua como camada intermediária de cache, armazenando temporariamente resultados de consultas frequentes para reduzir latência.

### Controle de Inicialização
Healthchecks combinados com `depends_on` asseguram que cada serviço só inicie quando suas dependências estiverem operacionais.

## Organização de Arquivos

```
desafio3/
├── app.py                 # Código da API Flask
├── requirements.txt       # Bibliotecas Python necessárias
├── Dockerfile.web         # Configuração da imagem web
├── docker-compose.yml     # Definição dos serviços
└── README.md              # Documentação
```

## Como Executar

### 1. Subir a Infraestrutura

```bash
cd desafio3
docker-compose up --build
```

### 2. Processo de Inicialização

Sequência automática:
1. PostgreSQL e Redis iniciam simultaneamente
2. Verificações de saúde são executadas
3. API Flask aguarda confirmação de ambos
4. Sistema fica pronto em aproximadamente 15 segundos

### 3. Testar a API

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
  -d '{"nome": "Monitor 4K", "preco": 1500.00, "estoque": 12}'
```

### 4. Encerrar Serviços

```bash
docker-compose down
```

Para remover também os dados persistidos:
```bash
docker-compose down -v
```

## Fluxos de Operação

### Leitura com Cache Hit
```
Requisição → API → Redis (encontrado) → Resposta
```

### Leitura com Cache Miss
```
Requisição → API → Redis (não encontrado) → PostgreSQL → API → Redis (salva) → Resposta
```

### Inserção de Dados
```
Requisição → API → PostgreSQL (insere) → Redis (limpa cache) → Resposta
```

## Demonstração de Cache

### Primeira Requisição (do Banco)
```bash
curl http://localhost:5000/produtos
```
Resposta:
```json
{
  "origem_dados": "banco_postgresql",
  "dados": [...]
}
```

### Segunda Requisição (do Cache)
```bash
curl http://localhost:5000/produtos
```
Resposta:
```json
{
  "origem_dados": "cache_redis",
  "dados": [...]
}
```

Logs mostrarão: `[CACHE] Dados recuperados do Redis - resposta otimizada`
3. API invalida cache (`DELETE produtos:all`)
4. Próxima consulta virá do banco (cache limpo)

### Controle de Dependências

```yaml
web:
  depends_on:
    db:
      condition: service_healthy
    cache:
      condition: service_healthy
```

Garante que `web` só inicia quando `db` e `cache` passam nos healthchecks.

## Testes de Validação

### Teste 1: Verificar Cache
```bash
# Primeira chamada
curl http://localhost:5000/produtos | grep origem_dados
# Resultado: "banco_postgresql"

# Segunda chamada (imediata)
curl http://localhost:5000/produtos | grep origem_dados
# Resultado: "cache_redis"
```

### Teste 2: Invalidação de Cache
```bash
# Criar produto
curl -X POST http://localhost:5000/produtos \
  -H "Content-Type: application/json" \
  -d '{"nome": "Teste", "preco": 100.00, "estoque": 5}'

# Próxima consulta vem do banco
curl http://localhost:5000/produtos | grep origem_dados
# Resultado: "banco_postgresql"
```

### Teste 3: Health Check
```bash
curl http://localhost:5000/health
```
Resposta esperada:
```json
{
  "web": "ok",
  "database": "ok",
  "cache": "ok"
}
```
