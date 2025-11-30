# Projeto FCCPD - Implementações Docker e Arquitetura de Microsserviços

Repositório contendo cinco implementações práticas explorando containerização e padrões de microsserviços, desenvolvido para a disciplina de Fundamentos de Computação em Nuvem e Processamento Distribuído.

## Organização do Repositório

```
/desafio1  - Comunicação entre Containers
/desafio2  - Persistência com Volumes
/desafio3  - Orquestração Multi-Serviços
/desafio4  - Arquitetura de Microsserviços
/desafio5  - Gateway para Microsserviços
```

## Requisitos do Sistema

- **Docker**: Versão 20.10+
- **Docker Compose**: Versão 2.0+

Validar instalação:
```bash
docker --version
docker-compose --version
```

## Instruções de Uso

Cada implementação possui documentação específica em seu diretório. Procedimento geral:

1. Acessar diretório do desafio:
   ```bash
   cd desafioX
   ```

2. Inicializar containers:
   ```bash
   docker-compose up --build
   ```

3. Encerrar execução:
   ```bash
   docker-compose down
   ```

## Visão Geral das Implementações

### Desafio 1 - Comunicação entre Containers
Sistema com dois containers interconectados via rede customizada: servidor HTTP Flask e cliente executando requisições periódicas.

### Desafio 2 - Persistência com Volumes
Implementação demonstrando durabilidade de dados através de volumes Docker com PostgreSQL.

### Desafio 3 - Orquestração Multi-Serviços
Sistema integrado com três componentes (API Flask, PostgreSQL, Redis) coordenados via Docker Compose com controle de dependências.

### Desafio 4 - Arquitetura de Microsserviços
Dois serviços autônomos comunicando via HTTP: serviço de cadastro e serviço de análises com processamento de métricas.

### Desafio 5 - Gateway para Microsserviços
Arquitetura distribuída com Gateway centralizando acesso a serviços de usuários e pedidos, incluindo orquestração de dados.

## Stack Tecnológica

- **Flask**: Framework para APIs REST
- **PostgreSQL**: Sistema de banco de dados
- **Redis**: Solução de cache
- **Docker & Docker Compose**: Plataforma de containers

