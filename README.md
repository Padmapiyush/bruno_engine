# Bruno Engine

Local-first personal AI operations assistant for Outlook intelligence, task automation, productivity optimization, and voice interaction.

## Monorepo Structure

- `docs/architecture.md` - full architecture and product/system design.
- `backend/` - FastAPI services, task engine, Graph integration starter.
- `frontend/` - Next.js dashboard starter UI.
- `infra/docker/` - local Docker Compose stack.

## Quick Start

1. Copy environment values:
   - `cp backend/.env.example backend/.env`
2. Run infrastructure:
   - `docker compose -f infra/docker/docker-compose.yml up --build`
3. Health check:
   - `curl http://localhost:8000/health`
