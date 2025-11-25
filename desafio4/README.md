# Desafio 4 - Microsserviços Independentes

## Descrição

Este desafio implementa dois microsserviços independentes que se comunicam via HTTP. O **Users Service** fornece informações de usuários, enquanto o **Analytics Service** consome esses dados e adiciona análises e informações combinadas (como dias ativos, status do usuário, etc.). Cada microsserviço possui seu próprio Dockerfile e é isolado em containers separados.

## Decisões Técnicas

- **Flask**: Framework web leve para ambos os microsserviços
- **Comunicação HTTP REST**: Padrão simples e desacoplado entre serviços
- **Isolamento por Container**: Cada microsserviço possui seu próprio Dockerfile
- **Nomes de Serviço como DNS**: Docker resolve automaticamente os nomes dos serviços na rede
- **Dados em Memória**: Users Service usa dados estáticos em memória (simplificado para demonstração)

## Componentes

### Microsserviço A - Users Service

**Responsabilidade**: Gerenciar e fornecer dados de usuários.

**Endpoints**:
- `GET /`: Informações do serviço
- `GET /users`: Retorna lista completa de usuários (JSON)
- `GET /users/<id>`: Retorna usuário específico por ID
- `GET /health`: Health check do serviço

**Dados retornados**:
```json
{
  "id": 1,
  "nome": "Ana Silva",
  "email": "ana.silva@email.com",
  "criado_em": "2023-01-15T10:00:00"
}
```

### Microsserviço B - Analytics Service

**Responsabilidade**: Consumir dados do Users Service e adicionar análises.

**Endpoints**:
- `GET /`: Informações do serviço
- `GET /analytics`: Análise de todos os usuários
- `GET /analytics/<id>`: Análise de usuário específico
- `GET /health`: Health check incluindo status do Users Service

**Informações combinadas**:
- Cálculo de dias ativos desde a criação
- Classificação do status (Novo, Ativo, Experiente, Veterano)
- Mensagens formatadas como: "Usuário X ativo desde Y (Z dias ativo)"

## Estrutura de Arquivos

```
desafio4/
├── users-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── analytics-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── app.py
├── docker-compose.yml
└── README.md
```

## Fluxos de Comunicação

### Fluxo 1: Listar Análise de Usuários
```
Cliente → Analytics Service → Users Service → Analytics Service → Cliente
```

### Fluxo 2: Análise de Usuário Específico
```
Cliente → Analytics Service → Users Service → Analytics Service → Cliente
```

## Instruções de Execução

### Pré-requisitos
- Docker instalado
- Docker Compose instalado

### Passo a Passo

1. **Navegue até a pasta do desafio:**
   ```bash
   cd desafio4
   ```

2. **Execute os microsserviços:**
   ```bash
   docker-compose up --build
   ```

3. **Aguardar inicialização:**
   - Users Service inicia na porta 8001
   - Analytics Service inicia na porta 8002
   - Analytics Service aguarda Users Service estar disponível

4. **Testar o Users Service diretamente:**

   **Listar todos os usuários:**
   ```bash
   curl http://localhost:8001/users
   ```

   **Buscar usuário específico:**
   ```bash
   curl http://localhost:8001/users/1
   ```

   **Health check:**
   ```bash
   curl http://localhost:8001/health
   ```

5. **Testar o Analytics Service:**

   **Análise de todos os usuários:**
   ```bash
   curl http://localhost:8002/analytics
   ```

   **Análise de usuário específico:**
   ```bash
   curl http://localhost:8002/analytics/1
   ```

   **Health check:**
   ```bash
   curl http://localhost:8002/health
   ```

6. **Ver logs de ambos os serviços:**
   ```bash
   docker-compose logs -f
   ```

7. **Parar os serviços:**
   ```bash
   docker-compose down
   ```

## Exemplos de Respostas

### Users Service - Listar Usuários
```bash
curl http://localhost:8001/users
```

Resposta:
```json
{
  "success": true,
  "count": 5,
  "data": [
    {
      "id": 1,
      "nome": "Ana Silva",
      "email": "ana.silva@email.com",
      "criado_em": "2023-01-15T10:00:00"
    },
    ...
  ]
}
```

### Analytics Service - Análise Completa
```bash
curl http://localhost:8002/analytics
```

Resposta:
```json
{
  "success": true,
  "source": "analytics-service",
  "users_source": "http://users-service:8001",
  "total_usuarios": 5,
  "total_ativos": 5,
  "data": [
    {
      "id": 1,
      "nome": "Ana Silva",
      "email": "ana.silva@email.com",
      "dias_ativo": 365,
      "status": "Veterano",
      "criado_em": "2023-01-15T10:00:00",
      "mensagem": "Usuário Ana Silva veterano desde 2023-01-15 (365 dias ativo)"
    },
    ...
  ]
}
```

### Analytics Service - Usuário Específico
```bash
curl http://localhost:8002/analytics/1
```

Resposta:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "nome": "Ana Silva",
    "email": "ana.silva@email.com",
    "dias_ativo": 365,
    "status": "Veterano",
    "criado_em": "2023-01-15T10:00:00",
    "mensagem": "Usuário Ana Silva veterano desde 2023-01-15 (365 dias ativo)"
  }
}
```

## Explicação da Comunicação HTTP

### Como os Serviços se Comunicam

1. **Resolução de Nomes**: Docker Compose cria uma rede interna onde os nomes dos serviços funcionam como hostnames DNS. O Analytics Service pode acessar o Users Service usando `http://users-service:8001`.

2. **Requisições HTTP**: O Analytics Service usa a biblioteca `requests` do Python para fazer chamadas HTTP ao Users Service:
   ```python
   response = requests.get(f"{USERS_SERVICE_URL}/users")
   ```

3. **Desacoplamento**: Os serviços são totalmente independentes. O Users Service não conhece o Analytics Service, mas o Analytics Service depende do Users Service.

4. **Tratamento de Erros**: O Analytics Service trata casos onde o Users Service não está disponível:
   - Retorna status 503 (Service Unavailable)
   - Health check mostra status de conexão

## Classificação de Status

O Analytics Service classifica usuários baseado nos dias ativos:

- **Novo**: 0-29 dias
- **Ativo**: 30-179 dias
- **Experiente**: 180-364 dias
- **Veterano**: 365+ dias

## Comandos Úteis

### Executar em background
```bash
docker-compose up -d
```

### Ver logs de um serviço específico
```bash
docker-compose logs -f users-service
docker-compose logs -f analytics-service
```

### Ver status dos containers
```bash
docker-compose ps
```

### Reiniciar um serviço específico
```bash
docker-compose restart users-service
```

### Executar comando dentro de um container
```bash
docker-compose exec users-service python -c "print('test')"
```

### Testar comunicação interna entre containers
```bash
docker-compose exec analytics-service wget -qO- http://users-service:8001/health
```

## Testes de Integração

### Teste 1: Verificar Comunicação entre Serviços
```bash
# 1. Verificar se Users Service está respondendo
curl http://localhost:8001/health

# 2. Verificar se Analytics Service consegue se conectar
curl http://localhost:8002/health
# Deve retornar "users_service_status": "connected"
```

### Teste 2: Fluxo Completo
```bash
# 1. Buscar dados direto do Users Service
curl http://localhost:8001/users/1

# 2. Buscar análise do Analytics Service (que consome Users Service)
curl http://localhost:8002/analytics/1
```

### Teste 3: Tratamento de Erro
```bash
# Parar o Users Service
docker-compose stop users-service

# Tentar acessar Analytics Service
curl http://localhost:8002/analytics
# Deve retornar erro 503
```

## Limpeza

```bash
docker-compose down
```

## Isolamento e Boas Práticas

### Isolamento por Container
- Cada microsserviço possui seu próprio Dockerfile
- Dependências independentes (requirements.txt separados)
- Portas isoladas (8001 e 8002)
- Containers podem ser executados independentemente

### Comunicação Desacoplada
- Comunicação via HTTP REST (padrão de indústria)
- Sem acoplamento direto (sem compartilhar código)
- Fácil de escalar e substituir serviços

### Variáveis de Ambiente
- `USERS_SERVICE_URL`: Configura a URL do Users Service
- Facilita testes e mudanças de ambiente

## Possíveis Melhorias

- Adicionar retry logic no Analytics Service
- Implementar circuit breaker pattern
- Adicionar autenticação entre serviços
- Usar message queue (RabbitMQ, Kafka) para comunicação assíncrona
- Implementar service discovery
- Adicionar logging estruturado
- Implementar versionamento de API

