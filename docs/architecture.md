# Local-First Personal AI Assistant Architecture

## 1. Product Architecture Overview
A **local-first desktop assistant** with Electron + Next.js UI and FastAPI backend running on the user's machine.

Core domains:
- **Ingestion**: Microsoft Graph sync for emails/calendar metadata.
- **Intelligence**: LLM-driven summarization, extraction, and briefing.
- **Execution**: Task engine with deterministic scoring + AI recommendations.
- **Interaction**: Dashboard, chat, and voice assistant.
- **Memory**: Postgres (source of truth) + Qdrant/Chroma (semantic context).

Why: local-first reduces privacy risk and latency while preserving extensibility to cloud services later.

## 2. System Design Diagram
```mermaid
flowchart LR
  UI[Electron + Next.js Dashboard] --> API[FastAPI Gateway]
  API --> AUTH[OAuth + Token Vault]
  API --> TASK[Task Engine]
  API --> AI[AI Orchestrator]
  API --> MEM[(Postgres)]
  AI --> VDB[(Qdrant/Chroma)]
  API --> SYNC[Graph Sync Worker]
  SYNC --> GRAPH[Microsoft Graph API]
  VOICE[Whisper + Piper] --> API
  API --> NOTIF[Reminder/Notification Worker]
```

## 3. Tech Stack Breakdown
- **Frontend**: Next.js App Router, React, Tailwind, shadcn/ui.
- **Desktop Wrapper**: Electron.
- **Backend**: FastAPI + SQLAlchemy + Pydantic v2.
- **Queue/Scheduler**: APScheduler (MVP), upgrade path to Celery + Redis.
- **AI Providers**: OpenAI first; provider abstraction for Ollama fallback.
- **Data**: PostgreSQL + pgcrypto + vector DB (Qdrant recommended).
- **Voice**: Whisper STT + Piper TTS local services.

Why: this stack balances speed-to-market with clear upgrade paths.

## 4. Database Schema
Main entities:
- `users`
- `oauth_tokens`
- `emails`
- `email_threads`
- `tasks`
- `task_dependencies`
- `briefings`
- `chat_messages`
- `memory_chunks`
- `audit_logs`

See `backend/app/models/*.py` for starter models.

## 5. Backend Architecture
Layers:
1. **API layer** (`api/v1`) for HTTP contracts.
2. **Service layer** (`services`) for orchestration/business logic.
3. **Persistence layer** (`models`, `db`) for transactions.
4. **Worker layer** (`workers`) for scheduled/background jobs.

Why: isolates changes and supports testing at each boundary.

## 6. Frontend Architecture
- Route groups for dashboard domains (`today`, `tasks`, `emails`, `analytics`, `chat`).
- Shared typed API client in `frontend/lib/api.ts`.
- Reusable UI primitives from shadcn + custom productivity widgets.

Why: domain-driven UI organization avoids monolithic page complexity.

## 7. AI Workflow Design
Pipeline:
1. New email event
2. Content normalization
3. LLM summarize + extract tasks/deadlines
4. Persist outputs
5. Run deterministic priority scoring
6. Generate daily briefing
7. Surface explainable recommendations

Why: deterministic + LLM hybrid gives reliability and explainability.

## 8. Outlook Integration Flow
1. Microsoft OAuth authorization code flow.
2. Store encrypted refresh/access tokens locally.
3. Initial sync via Graph messages endpoint.
4. Incremental sync using `delta` query + sync cursor.
5. Process unread/important/follow-up candidate messages.

Why: delta sync minimizes API and compute load.

## 9. Task Prioritization Logic
`priority_score = urgency*0.25 + deadline*0.2 + sender_importance*0.15 + business_impact*0.2 + overdue*0.1 + dependency_blocker*0.1`

- Normalize each signal to 0..100.
- Map score bands: Critical (85+), High (70+), Medium (45+), Low (<45).
- Always include explanation object for transparency.

## 10. Voice Pipeline Architecture
- Wake phrase detector (Porcupine/alternative) triggers streaming capture.
- Whisper local STT chunking.
- Intent router (task dictation, query, command).
- AI response streaming.
- Piper TTS for playback.

Why: local audio pipeline reduces privacy exposure and improves responsiveness.

## 11. API Endpoint Design
See `backend/app/api/v1/routes.py`:
- `/auth/microsoft/start`
- `/auth/microsoft/callback`
- `/emails/sync`
- `/emails/search`
- `/tasks` CRUD
- `/tasks/prioritize`
- `/briefings/today`
- `/chat/respond`

## 12. Folder Structure
See section and repo tree in root `README.md`.

## 13. Security Design
- AES-GCM encrypted token blob at rest.
- Secrets from `.env` + OS keyring adapter.
- Per-user row-level ownership checks.
- Signed audit logs for sensitive actions.
- Data retention and memory deletion endpoints.

## 14. MVP Roadmap
- **Phase 1**: Outlook sync, summaries, extraction, prioritization, dashboard, AI chat.
- **Phase 2**: Voice, analytics, reminders, calendar intelligence.
- **Phase 3**: Autonomy and behavioral optimization.

## 15. Deployment Plan
- Local Docker Compose for Postgres + Qdrant + backend + frontend.
- Electron packages backend/frontend binaries for desktop distribution.

## 16. Future Scaling Strategy
- Replace APScheduler with distributed queue.
- Multi-tenant cloud sync option.
- Policy engine for autonomous workflow safety.
- Model routing for cost/performance optimization.
