# Projeto FCCPD - Desafios Docker e Microsserviços

Este repositório contém 5 desafios práticos demonstrando conceitos fundamentais de Docker, Docker Compose e arquitetura de microsserviços. Cada desafio foi desenvolvido como uma aplicação completa e funcional, com documentação detalhada e instruções de execução.

## 📋 Estrutura do Projeto

```
projeto-fccpd-dois/
├── desafio1/          # Containers em Rede
├── desafio2/          # Volumes e Persistência
├── desafio3/          # Docker Compose Orquestrando Serviços
├── desafio4/          # Microsserviços Independentes
├── desafio5/          # Microsserviços com API Gateway
├── README.md          # Este arquivo
└── COMO_RODAR.md      # Guia rápido de execução
```

## 🎯 Visão Geral dos Desafios

### Desafio 1 - Containers em Rede (20 pts)
**Objetivo**: Criar dois containers que se comunicam por uma rede Docker customizada.

**Conceitos Demonstrados**:
- Criação de rede Docker personalizada
- Comunicação entre containers via nomes de serviço
- Configuração de serviços dependentes

**Componentes**:
- Servidor Flask na porta 8080
- Cliente fazendo requisições HTTP periódicas
- Rede Docker customizada `desafio1-network`

📁 [Ver Desafio 1](./desafio1/README.md)

---

### Desafio 2 - Volumes e Persistência (20 pts)
**Objetivo**: Demonstrar persistência de dados usando volumes Docker.

**Conceitos Demonstrados**:
- Volumes Docker nomeados
- Persistência de dados de banco de dados
- Recriação de containers mantendo dados

**Componentes**:
- Container PostgreSQL com banco de dados
- Volume persistente para dados do banco
- Container leitor que demonstra persistência

📁 [Ver Desafio 2](./desafio2/README.md)

---

### Desafio 3 - Docker Compose Orquestrando Serviços (25 pts)
**Objetivo**: Usar Docker Compose para orquestrar múltiplos serviços dependentes.

**Conceitos Demonstrados**:
- Orquestração de múltiplos serviços
- Dependências entre serviços (depends_on)
- Healthchecks para garantir inicialização correta
- Variáveis de ambiente

**Componentes**:
- Serviço Web (Flask API)
- Serviço Database (PostgreSQL)
- Serviço Cache (Redis)
- Comunicação e integração entre serviços

📁 [Ver Desafio 3](./desafio3/README.md)

---

### Desafio 4 - Microsserviços Independentes (20 pts)
**Objetivo**: Criar dois microsserviços independentes que se comunicam via HTTP.

**Conceitos Demonstrados**:
- Arquitetura de microsserviços
- Comunicação HTTP entre serviços
- Isolamento de serviços por container
- Desacoplamento entre serviços

**Componentes**:
- Users Service (fornece dados de usuários)
- Analytics Service (consome e processa dados)
- Comunicação HTTP REST

📁 [Ver Desafio 4](./desafio4/README.md)

---

### Desafio 5 - Microsserviços com API Gateway (25 pts)
**Objetivo**: Criar uma arquitetura com API Gateway centralizando o acesso a microsserviços.

**Conceitos Demonstrados**:
- Padrão API Gateway
- Roteamento de requisições
- Orquestração de múltiplos serviços
- Ponto único de entrada

**Componentes**:
- API Gateway (porta 8080)
- Users Service (porta 3001)
- Orders Service (porta 3002)
- Roteamento e orquestração

📁 [Ver Desafio 5](./desafio5/README.md)

---

## 🚀 Pré-requisitos

Para executar todos os desafios, você precisa ter instalado:

- **Docker**: Versão 20.10 ou superior
  - [Instruções de instalação](https://docs.docker.com/get-docker/)
- **Docker Compose**: Versão 2.0 ou superior
  - Geralmente incluído com Docker Desktop
  - [Instruções de instalação](https://docs.docker.com/compose/install/)

### Verificar Instalação

```bash
docker --version
docker-compose --version
```

### 🎯 Quer começar agora?

Veja o **[COMO_RODAR.md](./COMO_RODAR.md)** para um guia passo a passo completo!

## 📦 Tecnologias Utilizadas

- **Python 3.9**: Linguagem principal para os serviços
- **Flask**: Framework web para APIs REST
- **PostgreSQL**: Banco de dados relacional
- **Redis**: Cache em memória
- **Docker**: Containerização
- **Docker Compose**: Orquestração de containers
- **Alpine Linux**: Imagens base leves para containers

## 🏗️ Arquitetura Geral

O projeto evolui de conceitos simples para arquiteturas mais complexas:

1. **Desafio 1-2**: Conceitos básicos (rede, volumes)
2. **Desafio 3**: Orquestração simples com Docker Compose
3. **Desafio 4**: Arquitetura de microsserviços básica
4. **Desafio 5**: Arquitetura avançada com API Gateway

## 🚀 Início Rápido

### Executar um Desafio

1. **Abra o terminal** e navegue até a pasta do desafio:
   ```bash
   cd desafio1
   ```

2. **Execute os containers**:
   ```bash
   docker-compose up --build
   ```

3. **Pronto!** Os serviços estão rodando. Veja os logs no terminal.

4. **Para parar**, pressione `Ctrl+C` ou em outro terminal:
   ```bash
   docker-compose down
   ```

### Exemplos de Teste

**Desafio 1** - Testar servidor:
```bash
curl http://localhost:8080
```

**Desafio 3** - Testar API:
```bash
curl http://localhost:5000/produtos
```

**Desafio 5** - Testar Gateway:
```bash
curl http://localhost:8080/users
```

### 📖 Guia Completo

Para instruções detalhadas de cada desafio e resolução de problemas, consulte:
- **[COMO_RODAR.md](./COMO_RODAR.md)** - Guia completo passo a passo
- **README.md** de cada desafio - Documentação específica

## 📊 Estrutura de Pontuação

| Desafio | Pontos | Conceitos Avaliados |
|---------|--------|---------------------|
| Desafio 1 | 20 pts | Rede Docker, comunicação entre containers |
| Desafio 2 | 20 pts | Volumes, persistência de dados |
| Desafio 3 | 25 pts | Docker Compose, orquestração, dependências |
| Desafio 4 | 20 pts | Microsserviços, comunicação HTTP |
| Desafio 5 | 25 pts | API Gateway, orquestração avançada |
| **Total** | **110 pts** | |

## 📝 Documentação

Cada desafio contém:

- ✅ **README.md detalhado** com:
  - Descrição da solução
  - Arquitetura e decisões técnicas
  - Explicação do funcionamento
  - Instruções passo a passo
  - Exemplos de uso e testes

- ✅ **Dockerfiles** organizados e comentados
- ✅ **docker-compose.yml** com configurações adequadas
- ✅ **Código-fonte** limpo e bem estruturado

## 🧪 Testes e Validação

Todos os desafios incluem:

- Scripts de teste e validação
- Exemplos de requisições HTTP
- Comandos para verificar funcionamento
- Demonstrações de persistência e comunicação

## 🎓 Conceitos Aprendidos

Através dos desafios, você aprenderá:

### Docker
- Criação de imagens Docker
- Networks e comunicação entre containers
- Volumes e persistência de dados
- Healthchecks

### Docker Compose
- Orquestração de múltiplos serviços
- Dependências entre serviços
- Variáveis de ambiente
- Rede interna entre serviços

### Microsserviços
- Arquitetura de microsserviços
- Comunicação HTTP/REST
- Desacoplamento de serviços
- API Gateway pattern

### Boas Práticas
- Estrutura de projetos
- Documentação clara
- Código organizado
- Tratamento de erros

## 🔍 Estrutura de Cada Desafio

Cada pasta de desafio segue uma estrutura organizada:

```
desafioX/
├── Dockerfile(s)      # Definição de imagens
├── docker-compose.yml # Orquestração (quando aplicável)
├── app.py / *.py      # Código da aplicação
├── requirements.txt   # Dependências Python (quando aplicável)
├── *.sh / *.sql       # Scripts auxiliares (quando necessário)
└── README.md          # Documentação completa
```

## 🐛 Solução de Problemas

### Porta já em uso
Se encontrar erro de porta já em uso, você pode:
- Parar containers conflitantes: `docker-compose down`
- Alterar a porta no `docker-compose.yml`

### Containers não iniciam
- Verifique logs: `docker-compose logs`
- Verifique se Docker está rodando
- Limpe containers antigos: `docker system prune`

### Problemas de rede
- Verifique redes: `docker network ls`
- Remova redes antigas: `docker network prune`

## 📚 Referências

- [Documentação Docker](https://docs.docker.com/)
- [Docker Compose Documentation](https://docs.docker.com/compose/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Redis Documentation](https://redis.io/documentation)

## 👤 Autor

Desenvolvido como projeto acadêmico para demonstração de conhecimentos em Docker, Docker Compose e Arquitetura de Microsserviços.

## 📄 Licença

Este projeto é desenvolvido para fins educacionais.

## 🙏 Agradecimentos

- Professor pela proposta dos desafios
- Comunidade Docker pela excelente documentação
- Desenvolvedores das tecnologias utilizadas

---

**Nota**: Este projeto foi desenvolvido seguindo as especificações dos desafios. Todos os códigos foram criados especificamente para este projeto, demonstrando compreensão dos conceitos através de implementação prática.
