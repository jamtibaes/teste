# Quebeck — Sistema de Controle de Ativos

Sistema completo de gestão de equipamentos (coletores de dados, leitores de código de barras, impressoras térmicas, access points e acessórios) com sugestão de KIT via IA local.

## Stack

| Camada | Tecnologia |
|--------|-----------|
| Backend | FastAPI + SQLAlchemy + Alembic |
| Banco de dados | PostgreSQL 16 |
| Frontend | React 18 + TypeScript + Vite |
| IA (KIT sugestão) | Ollama + llama3.2:3b |
| Infra | Docker Compose + Nginx |

## Como subir

```bash
# 1. Copiar variáveis de ambiente
cp .env.example .env

# 2. Subir todos os serviços
docker-compose up -d

# 3. Baixar o modelo de IA (primeira vez, ~2GB)
docker exec -it <nome_container_ollama> ollama pull llama3.2:3b

# 4. Acessar
# Frontend:  http://localhost
# API Docs:  http://localhost/docs
# Ollama:    http://localhost:11434
```

## Módulos

| Módulo | Descrição |
|--------|-----------|
| Dashboard | Cards com totais por status, alertas de demo atrasada e contratos a vencer |
| Equipamentos | CRUD com filtros, importação CSV, histórico de movimentações |
| Recebimento | Entrada de equipamentos com checklist (ok/danificado/faltando) |
| Reservas | Solicitações de demo/contrato/locação + sugestão de KIT via IA |
| Movimentações | Transferências, envios, retornos com rastreio de localização |
| Inventário | Contagem física com leitura de RFID |
| Cadastros | Produtos, Acessórios, Fornecedores, Clientes, Contratos, Localizações |

## Design

- **Primário:** `#F26635`
- **Títulos:** `#383E42`
- **Texto:** `#5C656C`
- **Fundo:** `#ffffff`
- **Fonte:** Roboto

## Estrutura do projeto

```
├── backend/          # FastAPI
│   ├── app/
│   │   ├── models/   # SQLAlchemy models (15+ tabelas)
│   │   ├── schemas/  # Pydantic schemas
│   │   ├── api/v1/   # Endpoints REST
│   │   └── services/ # AI service (Ollama)
│   └── alembic/      # Migrações de banco
├── frontend/         # React + Vite + TypeScript
│   └── src/
│       ├── components/
│       ├── pages/
│       └── services/
├── docker-compose.yml
└── nginx.conf
```
