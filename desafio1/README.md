# Desafio 1 - Containers em Rede

## Descrição

Este desafio demonstra a comunicação entre dois containers Docker através de uma rede customizada. Um container executa um servidor web Flask na porta 8080, enquanto outro container realiza requisições HTTP periódicas para o servidor usando curl.

## Decisões Técnicas

- **Flask**: Escolhido por ser leve e fácil de configurar para demonstrar comunicação HTTP
- **Alpine Linux**: Usado no cliente por ser uma imagem minimalista com curl
- **Rede Bridge**: Tipo de rede customizada que permite comunicação entre containers pelo nome do serviço
- **Intervalo de 5 segundos**: Configurável via variável de ambiente para facilitar testes

## Componentes

### Servidor (server.py)
- Framework Flask
- Endpoints:
  - `GET /`: Retorna mensagem JSON com timestamp e hostname
  - `GET /health`: Endpoint de health check
- Expõe na porta 8080

### Cliente (client.sh)
- Script bash que faz requisições HTTP periódicas
- Usa curl para comunicação
- Mostra logs formatados com timestamp
- Configurável via variáveis de ambiente

## Estrutura de Arquivos

```
desafio1/
├── Dockerfile.server   
├── Dockerfile.client   
├── server.py      
├── client.sh          
├── docker-compose.yml  
└── README.md            
```

## Instruções de Execução

### Pré-requisitos
- Docker instalado
- Docker Compose instalado (recomendado) ou comandos Docker individuais

### Método 1: Usando Docker Compose (Recomendado)

1. **Navegue até a pasta do desafio:**
   ```bash
   cd desafio1
   ```

2. **Execute os containers usando Docker Compose:**
   ```bash
   docker-compose up --build
   ```

### Método 2: Usando comandos Docker individuais

Se preferir não usar Docker Compose, siga estes passos:

1. **Criar a rede Docker customizada:**
   ```bash
   docker network create desafio1-network
   ```

2. **Construir e executar o servidor:**
   ```bash
   docker build -f Dockerfile.server -t desafio1-server .
   docker run -d --name desafio1-server --network desafio1-network -p 8080:8080 desafio1-server
   ```

3. **Construir e executar o cliente:**
   ```bash
   docker build -f Dockerfile.client -t desafio1-client .
   docker run -d --name desafio1-client --network desafio1-network -e SERVER_HOST=desafio1-server -e SERVER_PORT=8080 desafio1-client
   ```

4. **Ver logs:**
   ```bash
   docker logs -f desafio1-client
   ```

5. **Limpar:**
   ```bash
   docker stop desafio1-server desafio1-client
   docker rm desafio1-server desafio1-client
   docker network rm desafio1-network
   ```

### Passo a Passo (Continuando após iniciar os containers)

3. **Observar os logs:**
   - Você verá os logs do servidor Flask iniciando
   - Em seguida, o cliente começará a fazer requisições a cada 5 segundos
   - Cada requisição mostrará a resposta JSON do servidor

4. **Testar manualmente (em outro terminal):**
   ```bash
   curl http://localhost:8080
   ```

5. **Verificar a rede Docker:**
   ```bash
   docker network inspect desafio1-network
   ```

6. **Verificar containers em execução:**
   ```bash
   docker ps
   ```

7. **Parar os containers:**
   ```bash
   docker-compose down
   ```

## Demonstração da Comunicação

### Logs do Servidor
```
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:8080
 * Running on http://172.18.0.2:8080
```

### Logs do Cliente
```
[2024-01-15 10:30:00] Fazendo requisição...
✓ Resposta recebida:
{
    "message": "Olá! Servidor Flask rodando na rede Docker",
    "timestamp": "2024-01-15 10:30:00",
    "hostname": "server"
}
---
```

## Explicação da Rede Docker

A rede `desafio1-network` é criada automaticamente pelo Docker Compose e permite que os containers se comuniquem usando o nome do serviço como hostname. Isso significa que o cliente pode acessar o servidor usando `http://server:8080` em vez de usar o IP interno.

### Verificar Comunicação entre Containers

```bash
# Executar comando no container cliente
docker exec desafio1-client ping -c 3 server

# Verificar resolução DNS
docker exec desafio1-client nslookup server
```

## Limpeza

Para remover tudo criado por este desafio:

```bash
docker-compose down
docker network rm desafio1-network 
```

