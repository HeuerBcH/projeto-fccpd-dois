# Desafio 1 - Containers em Rede

## Descrição da Solução

Implementação de comunicação entre containers usando rede Docker customizada. O sistema possui um servidor web Flask respondendo requisições HTTP e um cliente que realiza chamadas periódicas ao servidor, demonstrando a resolução de nomes DNS interna do Docker.

## Arquitetura e Decisões Técnicas

### Escolha do Flask
Utilizei Flask como servidor web pela sua simplicidade e leveza, ideal para demonstrar comunicação HTTP entre containers sem complexidade desnecessária.

### Rede Bridge Customizada
Criei uma rede bridge nomeada `desafio1-network` que permite que os containers se comuniquem usando nomes de serviço como hostnames, eliminando a necessidade de IPs fixos.

### Intervalo Configurável
O cliente realiza requisições a cada 5 segundos (configurável via variável INTERVAL), permitindo observar a comunicação contínua nos logs.

## Funcionamento

### Container Servidor
- **Tecnologia**: Flask (Python)
- **Porta**: 8080
- **Função**: Responde requisições HTTP com dados JSON incluindo timestamp e identificação do container
- **Endpoints**: 
  - `/` - Retorna informações do servidor
  - `/health` - Verificação de saúde

### Container Cliente  
- **Tecnologia**: Shell script com curl
- **Função**: Executa requisições HTTP periódicas ao servidor
- **Intervalo**: 5 segundos (personalizável)
- **Logs**: Exibe timestamp, status HTTP e resposta do servidor

### Rede Docker
- **Nome**: desafio1-network
- **Tipo**: Bridge
- **Função**: Permite comunicação entre containers usando resolução DNS interna

## Estrutura do Projeto

```
desafio1/
├── server.py              # Aplicação Flask do servidor
├── client.sh              # Script do cliente HTTP
├── Dockerfile.server      # Imagem do servidor
├── Dockerfile.client      # Imagem do cliente
├── docker-compose.yml     # Orquestração dos containers
└── README.md              # Esta documentação
```

## Instruções de Execução Passo a Passo

### 1. Iniciar os Containers

```bash
cd desafio1
docker-compose up --build
```

### 2. Observar a Comunicação

Após iniciar, você verá nos logs:
- Servidor Flask iniciando na porta 8080
- Cliente conectando e fazendo requisições periódicas
- Respostas JSON com timestamp e hostname

### 3. Testar Manualmente

Em outro terminal, teste o servidor diretamente:

```bash
curl http://localhost:8080
```

Resposta esperada:
```json
{
  "message": "Olá! Servidor Flask rodando na rede Docker",
  "timestamp": "2024-01-15 10:30:00",
  "hostname": "server"
}
```

### 4. Verificar a Rede

Inspecionar a rede customizada criada:

```bash
docker network inspect desafio1-network
```

### 5. Parar os Containers

```bash
docker-compose down
```

## Demonstração de Logs

### Saída do Cliente
```
=== Cliente iniciado ===
Fazendo requisições para http://server:8080
Intervalo: 5 segundos

[2024-01-15 10:30:00] Fazendo requisição...
✓ Resposta recebida (HTTP 200):
{"message":"Olá! Servidor Flask rodando na rede Docker","timestamp":"2024-01-15 10:30:00","hostname":"server"}
---
[2024-01-15 10:30:05] Fazendo requisição...
✓ Resposta recebida (HTTP 200):
...
```

## Explicação Técnica

### Como Funciona a Comunicação

1. **Criação da Rede**: Docker Compose cria automaticamente a rede bridge `desafio1-network`
2. **Resolução DNS**: Docker fornece DNS interno que resolve `server` para o IP do container servidor
3. **Requisição HTTP**: Cliente usa `curl` para fazer GET em `http://server:8080`
4. **Resposta**: Servidor Flask processa e retorna JSON com informações
5. **Loop**: Cliente aguarda 5 segundos e repete o processo

### Vantagens da Rede Customizada

- Isolamento: Containers só se comunicam dentro da rede definida
- DNS automático: Não precisa saber IPs dos containers
- Flexibilidade: Fácil adicionar mais containers à mesma rede
- Segurança: Rede isolada da rede padrão do Docker

## Testes de Validação

### Teste 1: Verificar Conectividade
```bash
docker exec desafio1-client ping -c 3 server
```

### Teste 2: Verificar DNS
```bash
docker exec desafio1-client nslookup server
```

### Teste 3: Requisição Manual
```bash
docker exec desafio1-client curl -s http://server:8080
```
