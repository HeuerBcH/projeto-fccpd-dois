# Desafio 5 - Microsserviços com API Gateway

## Descrição

Este desafio implementa uma arquitetura de microsserviços com um **API Gateway** que centraliza o acesso a dois microsserviços: **Users Service** (fornece dados de usuários) e **Orders Service** (fornece dados de pedidos). O Gateway expõe endpoints unificados (`/users` e `/orders`) e orquestra as chamadas aos microsserviços, funcionando como ponto único de entrada para a aplicação.

## Arquitetura

```
                    ┌─────────────────┐
                    │   Cliente/User  │
                    └────────┬────────┘
                             │
                             │ HTTP
                             ▼
                    ┌─────────────────┐
                    │   API Gateway   │
                    │   Porta 8080    │
                    │  (Ponto Único)  │
                    └────────┬────────┘
                             │
                    ┌────────┴────────┐
                    │                 │
                    ▼                 ▼
         ┌─────────────────┐ ┌─────────────────┐
         │  Users Service  │ │ Orders Service  │
         │   Porta 3001    │ │   Porta 3002    │
         └─────────────────┘ └─────────────────┘

         Todos conectados na rede: desafio5-network
```

## Decisões Técnicas

- **API Gateway Pattern**: Padrão de arquitetura que centraliza o acesso aos microsserviços
- **Flask**: Framework web leve para todos os serviços
- **Orquestração**: Gateway combina dados de múltiplos serviços quando necessário
- **Healthchecks**: Garantem que serviços estejam prontos antes do gateway iniciar
- **Isolamento**: Cada serviço em container separado com seu próprio Dockerfile
- **Roteamento Inteligente**: Gateway roteia requisições para o serviço correto

## Componentes

### API Gateway

**Responsabilidade**: Ponto único de entrada, roteamento e orquestração.

**Endpoints expostos**:
- `GET /`: Informações da API Gateway
- `GET /users`: Lista todos os usuários (roteia para Users Service)
- `GET /users/<id>`: Busca usuário por ID (roteia para Users Service)
- `GET /orders`: Lista todos os pedidos (roteia para Orders Service)
- `GET /orders/<id>`: Busca pedido por ID (roteia para Orders Service)
- `GET /users/<id>/orders`: **Orquestração** - Combina dados de usuário e pedidos
- `GET /health`: Health check de todos os serviços

**Funcionalidades**:
- Roteamento transparente de requisições
- Orquestração (combina dados de múltiplos serviços)
- Tratamento de erros centralizado
- Health check agregado

### Users Service

**Responsabilidade**: Gerenciar dados de usuários.

**Endpoints internos**:
- `GET /users`: Lista todos os usuários
- `GET /users/<id>`: Busca usuário por ID
- `GET /health`: Health check

**Dados retornados**:
```json
{
  "id": 1,
  "nome": "Ana Silva",
  "email": "ana.silva@email.com",
  "telefone": "+55 11 98765-4321",
  "endereco": "Rua das Flores, 123 - São Paulo, SP"
}
```

### Orders Service

**Responsabilidade**: Gerenciar dados de pedidos.

**Endpoints internos**:
- `GET /orders`: Lista todos os pedidos (aceita `?user_id=X` como filtro)
- `GET /orders/<id>`: Busca pedido por ID
- `GET /orders/user/<id>`: Pedidos de um usuário específico
- `GET /health`: Health check

**Dados retornados**:
```json
{
  "id": 1,
  "user_id": 1,
  "produto": "Notebook Dell",
  "quantidade": 1,
  "valor_total": 3500.00,
  "status": "entregue",
  "data_pedido": "2024-01-10T10:00:00",
  "data_entrega": "2024-01-15T14:30:00"
}
```

## Estrutura de Arquivos

```
desafio5/
├── gateway/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── users-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── orders-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── docker-compose.yml
└── README.md
```

## Fluxos de Comunicação

### Fluxo 1: Roteamento Simples (GET /users)
```
Cliente → Gateway → Users Service → Gateway → Cliente
```

### Fluxo 2: Orquestração (GET /users/1/orders)
```
Cliente → Gateway → Users Service ───┐
                      ┌───────────────┤
                      │               │
                      ▼               ▼
                  Gateway ← Orders Service
                      │
                      ▼
                   Cliente
(Gateway combina dados de ambos os serviços)
```

### Fluxo 3: Roteamento com Filtro (GET /orders?user_id=1)
```
Cliente → Gateway → Orders Service → Gateway → Cliente
                        (filtra)
```

## Instruções de Execução

### Pré-requisitos
- Docker instalado
- Docker Compose instalado

### Passo a Passo

1. **Navegue até a pasta do desafio:**
   ```bash
   cd desafio5
   ```

2. **Execute todos os serviços:**
   ```bash
   docker-compose up --build
   ```

3. **Aguardar inicialização:**
   - Users Service e Orders Service iniciam primeiro
   - Healthchecks são executados
   - Gateway aguarda ambos estarem prontos
   - Inicialização completa leva cerca de 10-15 segundos

4. **Testar o Gateway (ponto único de entrada):**

   **Informações do Gateway:**
   ```bash
   curl http://localhost:8080
   ```

   **Listar usuários via Gateway:**
   ```bash
   curl http://localhost:8080/users
   ```

   **Buscar usuário específico:**
   ```bash
   curl http://localhost:8080/users/1
   ```

   **Listar pedidos via Gateway:**
   ```bash
   curl http://localhost:8080/orders
   ```

   **Buscar pedido específico:**
   ```bash
   curl http://localhost:8080/orders/1
   ```

   **Orquestração: Pedidos de um usuário (combinando dados):**
   ```bash
   curl http://localhost:8080/users/1/orders
   ```

   **Health check de todos os serviços:**
   ```bash
   curl http://localhost:8080/health
   ```

5. **Testar serviços diretamente (sem Gateway):**

   **Users Service:**
   ```bash
   curl http://localhost:3001/users
   ```

   **Orders Service:**
   ```bash
   curl http://localhost:3002/orders
   ```

6. **Ver logs:**
   ```bash
   docker-compose logs -f gateway
   ```

7. **Parar todos os serviços:**
   ```bash
   docker-compose down
   ```

## Exemplos de Respostas

### Gateway - Listar Usuários
```bash
curl http://localhost:8080/users
```

Resposta:
```json
{
  "success": true,
  "gateway": "api-gateway",
  "service": "users-service",
  "count": 3,
  "data": [
    {
      "id": 1,
      "nome": "Ana Silva",
      "email": "ana.silva@email.com",
      ...
    }
  ]
}
```

### Gateway - Listar Pedidos
```bash
curl http://localhost:8080/orders
```

Resposta:
```json
{
  "success": true,
  "gateway": "api-gateway",
  "service": "orders-service",
  "count": 5,
  "data": [
    {
      "id": 1,
      "user_id": 1,
      "produto": "Notebook Dell",
      "valor_total": 3500.00,
      ...
    }
  ]
}
```

### Gateway - Orquestração (Pedidos de um Usuário)
```bash
curl http://localhost:8080/users/1/orders
```

Resposta:
```json
{
  "success": true,
  "gateway": "api-gateway",
  "user": {
    "id": 1,
    "nome": "Ana Silva",
    "email": "ana.silva@email.com",
    ...
  },
  "orders": {
    "count": 2,
    "total_gasto": 3650.00,
    "data": [
      {
        "id": 1,
        "user_id": 1,
        "produto": "Notebook Dell",
        "valor_total": 3500.00,
        ...
      },
      {
        "id": 2,
        "user_id": 1,
        "produto": "Mouse Logitech",
        "valor_total": 150.00,
        ...
      }
    ]
  }
}
```

### Gateway - Health Check
```bash
curl http://localhost:8080/health
```

Resposta:
```json
{
  "gateway": "api-gateway",
  "timestamp": "2024-01-15T10:30:00",
  "services": {
    "gateway": "ok",
    "users_service": "ok",
    "orders_service": "ok"
  }
}
```

## Explicação da Arquitetura

### API Gateway como Ponto Único de Entrada

O Gateway centraliza todas as requisições, oferecendo:
- **Unificação**: Cliente só precisa conhecer uma URL (http://localhost:8080)
- **Desacoplamento**: Cliente não precisa saber sobre os microsserviços internos
- **Orquestração**: Pode combinar dados de múltiplos serviços
- **Tratamento de Erros**: Erros são tratados de forma centralizada
- **Logging**: Logs centralizados facilitam debugging

### Roteamento

O Gateway roteia requisições baseado no path:
- `/users/*` → Users Service
- `/orders/*` → Orders Service
- `/users/<id>/orders` → Orquestração (chama ambos)

### Orquestração

O endpoint `/users/<id>/orders` demonstra orquestração:
1. Gateway recebe requisição
2. Busca dados do usuário no Users Service
3. Busca pedidos do usuário no Orders Service
4. Combina os dados e calcula total gasto
5. Retorna resposta unificada ao cliente

## Testes e Demonstrações

### Teste 1: Gateway como Ponto Único

```bash
# Cliente acessa apenas o Gateway
curl http://localhost:8080/users
curl http://localhost:8080/orders

# Não precisa saber sobre os serviços internos
# (mesmo que eles estejam acessíveis diretamente)
```

### Teste 2: Orquestração

```bash
# Endpoint que combina dados de dois serviços
curl http://localhost:8080/users/1/orders

# Retorna usuário + pedidos + total gasto
# (dados combinados pelo Gateway)
```

### Teste 3: Filtros

```bash
# Gateway passa filtros para o serviço
curl http://localhost:8080/orders?user_id=1
```

### Teste 4: Health Check Agregado

```bash
# Gateway verifica todos os serviços
curl http://localhost:8080/health
# Retorna status de gateway + users + orders
```

### Teste 5: Tratamento de Erros

```bash
# Parar um serviço
docker-compose stop users-service

# Gateway retorna erro estruturado
curl http://localhost:8080/users
# Resposta: 503 Service Unavailable
```

## Comandos Úteis

### Executar em background
```bash
docker-compose up -d
```

### Ver logs de um serviço específico
```bash
docker-compose logs -f gateway
docker-compose logs -f users-service
docker-compose logs -f orders-service
```

### Ver status de todos os serviços
```bash
docker-compose ps
```

### Reiniciar apenas o Gateway
```bash
docker-compose restart gateway
```

### Testar comunicação interna
```bash
# Gateway acessando Users Service
docker-compose exec gateway wget -qO- http://users-service:3001/health

# Gateway acessando Orders Service
docker-compose exec gateway wget -qO- http://orders-service:3002/health
```

## Vantagens do API Gateway

1. **Ponto Único de Entrada**: Cliente só conhece uma URL
2. **Desacoplamento**: Mudanças nos microsserviços não afetam clientes
3. **Orquestração**: Combina dados de múltiplos serviços
4. **Segurança Centralizada**: Autenticação/autorização em um único lugar
5. **Rate Limiting**: Controle de taxa de requisições centralizado
6. **Logging**: Logs centralizados facilitam monitoramento
7. **Transformação de Dados**: Pode transformar formatos entre serviços
8. **Load Balancing**: Distribuição de carga entre instâncias

## Limpeza

```bash
docker-compose down
```

## Melhorias Futuras

- Implementar autenticação/autorização no Gateway
- Adicionar rate limiting
- Implementar cache no Gateway
- Adicionar circuit breaker pattern
- Implementar retry logic
- Adicionar logging estruturado (JSON)
- Implementar métricas e monitoring
- Adicionar API versioning
- Implementar request/response transformation
- Adicionar WebSocket support

