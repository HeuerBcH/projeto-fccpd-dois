# Como Rodar o Projeto

Guia rápido para executar cada desafio do projeto.

## 📝 Resumo Rápido

```
Para QUALQUER desafio:
1. cd desafio[NÚMERO]
2. docker-compose up --build
3. Pronto! ✅
```

**Exemplo:**
```bash
cd desafio1
docker-compose up --build
```

**Para parar:** Pressione `Ctrl+C` ou execute `docker-compose down` em outro terminal.

## Pré-requisitos

Certifique-se de ter instalado:
- **Docker** (versão 20.10 ou superior)
- **Docker Compose** (versão 2.0 ou superior)

### Verificar instalação:
```bash
docker --version
docker-compose --version
```

Se não tiver instalado, baixe em: https://www.docker.com/products/docker-desktop

---

## Desafio 1 - Containers em Rede

### Executar:
```bash
cd desafio1
docker-compose up --build
```

### O que acontece:
- Servidor Flask inicia na porta 8080
- Cliente faz requisições HTTP a cada 5 segundos
- Logs mostram a comunicação entre containers

### Testar manualmente:
Em outro terminal:
```bash
curl http://localhost:8080
```

### Parar:
Pressione `Ctrl+C` ou em outro terminal:
```bash
docker-compose down
```

---

## Desafio 2 - Volumes e Persistência

### Executar:
```bash
cd desafio2
docker-compose up --build
```

### O que acontece:
- Banco PostgreSQL inicia
- Container leitor conecta e exibe dados
- Dados são persistidos em volume

### Testar persistência:
```bash
# Parar containers
docker-compose down

# Recriar containers
docker-compose up

```

### Parar:
```bash
docker-compose down
```

### Remover tudo (incluindo dados):
```bash
docker-compose down -v
```

---

## Desafio 3 - Docker Compose Orquestrando Serviços

### Executar:
```bash
cd desafio3
docker-compose up --build
```

### O que acontece:
- PostgreSQL inicia primeiro
- Redis inicia em seguida
- API web aguarda ambos estarem prontos
- Todos os serviços se comunicam

### Testar a API:
```bash
# Listar produtos
curl http://localhost:5000/produtos

# Buscar produto específico
curl http://localhost:5000/produtos/1

# Criar novo produto
curl -X POST http://localhost:5000/produtos \
  -H "Content-Type: application/json" \
  -d '{"nome": "Monitor", "preco": 800.00, "estoque": 15}'

# Health check
curl http://localhost:5000/health
```

### Parar:
```bash
docker-compose down
```

---

## Desafio 4 - Microsserviços Independentes

### Executar:
```bash
cd desafio4
docker-compose up --build
```

### O que acontece:
- Users Service inicia na porta 8001
- Analytics Service inicia na porta 8002
- Analytics consome dados do Users Service

### Testar:
```bash
# Testar Users Service diretamente
curl http://localhost:8001/users

# Testar Analytics Service (consome Users)
curl http://localhost:8002/analytics

# Análise de usuário específico
curl http://localhost:8002/analytics/1
```

### Parar:
```bash
docker-compose down
```

---

## Desafio 5 - Microsserviços com API Gateway

### Executar:
```bash
cd desafio5
docker-compose up --build
```

### O que acontece:
- Users Service inicia na porta 3001
- Orders Service inicia na porta 3002
- Gateway inicia na porta 8080 (ponto único de entrada)
- Gateway roteia requisições para os serviços

### Testar via Gateway:
```bash
# Listar usuários
curl http://localhost:8080/users

# Listar pedidos
curl http://localhost:8080/orders

# Pedidos de um usuário
curl http://localhost:8080/users/1/orders

# Health check
curl http://localhost:8080/health
```

### Parar:
```bash
docker-compose down
```

---

## Executar Todos os Desafios

Se quiser testar todos de uma vez, abra 5 terminais:

```bash
# Terminal 1
cd desafio1 && docker-compose up

# Terminal 2
cd desafio2 && docker-compose up

# Terminal 3
cd desafio3 && docker-compose up

# Terminal 4
cd desafio4 && docker-compose up

# Terminal 5
cd desafio5 && docker-compose up
```

---

## Comandos Úteis

### Ver logs de um serviço específico:
```bash
docker-compose logs -f nome-do-servico
```

### Ver status dos containers:
```bash
docker-compose ps
```

### Executar em background:
```bash
docker-compose up -d
```

### Parar serviços em background:
```bash
docker-compose down
```

### Reconstruir imagens:
```bash
docker-compose up --build
```

### Limpar tudo (containers, volumes, imagens):
```bash
docker-compose down -v --rmi all
```

---

## Resolução de Problemas

### Porta já está em uso:
```bash
# Ver o que está usando a porta
netstat -ano | findstr :8080  # Windows
lsof -i :8080  # Linux/Mac

# Ou altere a porta no docker-compose.yml
```

### Container não inicia:
```bash
# Ver logs detalhados
docker-compose logs nome-do-servico

# Reconstruir do zero
docker-compose down -v
docker-compose up --build
```

### Erro de permissão (Linux):
```bash
sudo docker-compose up --build
```

### Limpar cache do Docker:
```bash
docker system prune -a
```

---

## Ordem Recomendada de Testes

1. **Desafio 1** - Mais simples, testa comunicação básica
2. **Desafio 2** - Testa persistência
3. **Desafio 3** - Testa orquestração de múltiplos serviços
4. **Desafio 4** - Testa microsserviços independentes
5. **Desafio 5** - Testa API Gateway (mais complexo)

---

## Dicas

- Sempre use `--build` na primeira execução
- Leia os logs para entender o que está acontecendo
- Teste os endpoints conforme descrito acima
- Os desafios são independentes, podem ser executados em qualquer ordem

---

Para mais detalhes, consulte o README.md de cada desafio!

