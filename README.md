# Unified AI Command Centre - Prototype (Full Working Prototype)

This prototype contains:
- Backend (FastAPI) with basic endpoints and AI stubs
- Frontend (Next.js) skeleton
- Postgres DB schema (models.sql)
- Redis-based workflow worker skeleton
- Sample templates & workflows
- docker-compose.yml to run everything locally

## Quick start (local)
1. Clone or extract the ZIP
2. cd unified-ai-command-centre-prototype
3. docker-compose up --build

Initialize DB inside the backend container:
- docker-compose exec backend bash
- apt-get update && apt-get install -y postgresql-client
- psql postgresql://gpuser:gppass@postgres:5432/gphdb -f /app/db/models.sql

Run the worker (in backend container):
- python -m app.services.workflow_worker

API:
- Backend: http://localhost:8000
- Frontend: http://localhost:3000

Notes:
- This is a starter prototype. AI and WhatsApp integrations are stubbed and need real models / BSPs for production.
