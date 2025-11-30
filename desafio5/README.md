# Desafio 5 - Gateway para Microsserviços

## Descrição da Solução

Arquitetura distribuída implementando padrão API Gateway como ponto centralizado de acesso. O sistema integra dois microsserviços independentes: um gerenciando cadastro de usuários e outro controlando pedidos. O Gateway unifica a interface externa, roteando requisições e orquestrando chamadas múltiplas quando necessário.

## Arquitetura e Decisões de Design

### Padrão Gateway
Centralização do acesso externo através de um único ponto de entrada, abstraindo a complexidade interna da arquitetura.

### Tecnologia Unificada
Flask utilizado em todos os componentes para consistência e simplicidade de manutenção.

### Orquestração de Requisições
Gateway capaz de combinar dados de múltiplos serviços em uma única resposta quando necessário.

### Controle de Dependências
Healthchecks asseguram que microsserviços estejam operacionais antes do Gateway aceitar tráfego.

### Isolamento de Serviços
Cada componente em container dedicado com configuração e dependências isoladas.

## Componentes da Arquitetura

### Gateway (Porta 8080)

**Finalidade**: Interface única para clientes externos, coordenando acesso aos serviços internos.

**Rotas públicas**:
- `/` - Informações do sistema
- `/users` - Acesso ao cadastro (proxy)
- `/users/<id>` - Consulta individual (proxy)
- `/orders` - Acesso a pedidos (proxy)
- `/orders/<id>` - Consulta de pedido (proxy)
- `/users/<id>/orders` - Dados combinados (orquestração)
- `/health` - Status agregado do sistema

**Capacidades**:
- Roteamento transparente entre serviços
- Agregação de dados de múltiplas fontes
- Gestão centralizada de erros
- Monitoramento unificado de saúde

### Serviço de Usuários (Porta 3001 - Interna)

**Finalidade**: Manter e disponibilizar informações cadastrais.

**Interface**:
- `/users` - Listagem completa
- `/users/<id>` - Busca por identificador
- `/health` - Verificação de status

**Estrutura de dados**:
```json
{
  "id": 1,
  "nome": "Lucas Martins",
  "email": "lucas.martins@loja.com.br",
  "telefone": "+55 11 91234-5678",
  "endereco": "Av. Paulista, 1500 - São Paulo, SP"
}
```

### Serviço de Pedidos (Porta 3002 - Interna)

**Finalidade**: Controlar e fornecer dados de transações.

**Interface**:
- `/orders` - Listagem (suporta filtro `?user_id=X`)
- `/orders/<id>` - Consulta por identificador
- `/orders/user/<id>` - Pedidos de usuário específico
- `/health` - Verificação de status

**Estrutura de dados**:
```json
{
  "id": 1,
  "user_id": 1,
  "produto": "Smartphone Samsung Galaxy",
  "quantidade": 1,
  "valor_total": 2800.00,
  "status": "entregue",
  "data_pedido": "2024-01-08T14:20:00",
  "data_entrega": "2024-01-14T10:15:00"
}
```

## Organização do Projeto

```
desafio5/
├── gateway/                # Ponto de entrada
│   ├── app.py              # Lógica de roteamento
│   ├── requirements.txt    # Dependências
│   └── Dockerfile          # Imagem
├── users-service/          # Gerenciamento de usuários
│   ├── app.py              # API de cadastro
│   ├── requirements.txt    # Dependências
│   └── Dockerfile          # Imagem
├── orders-service/         # Gerenciamento de pedidos
│   ├── app.py              # API de transações
│   ├── requirements.txt    # Dependências
│   └── Dockerfile          # Imagem
├── docker-compose.yml      # Orquestração
└── README.md               # Documentação
```

## Padrões de Comunicação

### Proxy Simples
```
Cliente → Gateway → Serviço Específico → Gateway → Cliente
```
Gateway atua como intermediário transparente.

### Orquestração de Dados
```
Cliente → Gateway ─┬─ Users Service
                   └─ Orders Service
                   │
                   ▼ (combina resultados)
                Cliente
```
Gateway busca dados de múltiplas fontes e agrega em resposta única.

### Exemplo de Orquestração (GET /users/1/orders)
1. Gateway recebe requisição
2. Busca dados do usuário no Users Service
3. Busca pedidos do usuário no Orders Service
4. Calcula total gasto
5. Retorna resposta consolidada

## Como Executar

### 1. Inicializar Sistema

```bash
cd desafio5
docker-compose up --build
```

### 2. Aguardar Prontidão

Sequência de inicialização:
1. Users Service e Orders Service sobem
2. Healthchecks validam disponibilidade
3. Gateway inicia após confirmação
4. Sistema pronto em ~15 segundos

### 3. Testar via Gateway

**Acessar cadastro de usuários:**
```bash
curl http://localhost:8080/users
curl http://localhost:8080/users/1
```

**Consultar pedidos:**
```bash
curl http://localhost:8080/orders
curl http://localhost:8080/orders/1
```

**Obter dados combinados (orquestração):**
```bash
curl http://localhost:8080/users/1/orders
```

**Verificar saúde do sistema:**
```bash
curl http://localhost:8080/health
```

### 4. Encerrar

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

