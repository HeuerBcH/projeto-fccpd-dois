# Desafio 4 - Arquitetura de Microsserviços

## Descrição da Solução

Criação de arquitetura baseada em microsserviços com dois componentes autônomos comunicando-se via protocolo HTTP. O primeiro serviço (Users) disponibiliza dados cadastrais, enquanto o segundo (Analytics) processa essas informações agregando métricas como tempo de atividade e classificação de perfil. Cada componente opera em container isolado com configuração independente.

## Arquitetura e Escolhas de Implementação

### Tecnologia Base
Flask escolhido como framework pela sua simplicidade e adequação para construção de APIs leves.

### Protocolo de Comunicação
REST sobre HTTP estabelece interface desacoplada entre serviços, permitindo evolução independente.

### Containerização
Cada serviço possui Dockerfile próprio, garantindo isolamento completo de dependências e ambiente.

### Resolução de Nomes
Docker provê DNS interno permitindo que serviços se localizem por nome sem necessidade de IPs fixos.

### Armazenamento de Dados
Dados mantidos em memória para simplificar demonstração do padrão arquitetural.

## Componentes da Arquitetura

### Serviço de Usuários (Porta 8001)

**Finalidade**: Prover acesso a informações cadastrais de usuários.

**Rotas disponíveis**:
- `/` - Metadados do serviço
- `/users` - Listagem completa do cadastro
- `/users/<id>` - Consulta individual por identificador
- `/health` - Verificação de disponibilidade

**Formato de resposta**:
```json
{
  "id": 1,
  "nome": "Roberto Mendes",
  "email": "roberto.mendes@empresa.com.br",
  "criado_em": "2023-02-10T08:30:00"
}
```

### Serviço de Análises (Porta 8002)

**Finalidade**: Processar dados do serviço de usuários agregando métricas calculadas.

**Rotas disponíveis**:
- `/` - Metadados do serviço
- `/analytics` - Relatório completo com métricas
- `/analytics/<id>` - Análise individual
- `/health` - Status incluindo conectividade com Users Service

**Métricas geradas**:
- Tempo de atividade (dias desde cadastro)
- Categoria de perfil (Novo/Ativo/Experiente/Veterano)
- Descrição textual do status

## Organização do Projeto

```
desafio4/
├── users-service/          # Serviço de cadastro
│   ├── app.py              # Lógica da API
│   ├── requirements.txt    # Dependências
│   └── Dockerfile          # Imagem Docker
├── analytics-service/      # Serviço de métricas
│   ├── app.py              # Lógica de análise
│   ├── requirements.txt    # Dependências
│   └── Dockerfile          # Imagem Docker
├── docker-compose.yml      # Orquestração
└── README.md               # Documentação
```

## Padrões de Interação

### Consulta com Processamento
```
Requisição → Analytics → Users (busca dados) → Analytics (processa) → Resposta
```

### Fluxo de Dados
1. Cliente solicita análise ao Analytics Service
2. Analytics requisita dados brutos ao Users Service
3. Users retorna informações cadastrais
4. Analytics calcula métricas e classifica perfil
5. Resposta enriquecida retorna ao cliente

## Como Executar

### 1. Inicializar Serviços

```bash
cd desafio4
docker-compose up --build
```

### 2. Aguardar Prontidão

Ambos os serviços iniciam:
- Users Service: porta 8001
- Analytics Service: porta 8002

Analytics aguarda Users estar respondendo antes de processar requisições.

### 3. Testar Funcionalidades

**Acessar serviço de cadastro:**
```bash
curl http://localhost:8001/users
curl http://localhost:8001/users/1
```

**Obter análises processadas:**
```bash
curl http://localhost:8002/analytics
curl http://localhost:8002/analytics/1
```

**Verificar saúde dos serviços:**
```bash
curl http://localhost:8001/health
curl http://localhost:8002/health
```

### 4. Encerrar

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

