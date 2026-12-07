# lead-qualifier-api

An LLM-powered lead qualification service, built as a FastAPI app: structured
outputs, tool use (function calling), a from-scratch RAG pipeline over pgvector,
and a hand-rolled agent loop. No LangChain/LangGraph/CrewAI — every abstraction
here is one you can read top to bottom.

## Endpoints

| Method | Path                     | What it does                                                              |
|--------|--------------------------|----------------------------------------------------------------------------|
| GET    | `/health`                | Liveness check                                                             |
| POST   | `/qualify-lead`          | Scores a lead 1-10 from a free-text description (structured output only)  |
| POST   | `/qualify-lead/with-tools` | Same, but the model calls a `lookup_company_firmographics` tool first    |
| POST   | `/ask`                   | RAG: answers a question from `docs/*.md` with citations                   |
| POST   | `/research-lead`         | Sales-research agent: researches a company, drafts an outreach email      |

## Architecture

```
app/
├── config.py       # env vars only — never hardcode secrets
├── models.py        # Pydantic request/response schemas
├── llm.py            # OpenAI wrapper: structured outputs + tool use
├── main.py            # FastAPI app, wires up routers
├── rag/
│   ├── chunking.py    # paragraph-aware text chunking
│   ├── embeddings.py  # OpenAI embeddings call
│   ├── store.py       # pgvector schema + similarity search
│   └── qa.py          # retrieve -> prompt -> answer with citations
├── agent/
│   └── loop.py        # raw while-loop agent: LLM + tools, no framework
└── routers/           # one file per endpoint group
```

## Quick start with Ollama (local models, no API cost)

Needs Docker Desktop and Ollama running.

**One-time setup**

```powershell
ollama pull gpt-oss:latest
ollama pull qwen3-embedding:0.6b
copy .env.example .env     # skip if you already have a .env
```

Set these in `.env`:

```
OPENAI_API_KEY=ollama
OPENAI_BASE_URL=http://localhost:11434/v1
DOCKER_OPENAI_BASE_URL=http://host.docker.internal:11434/v1
OPENAI_MODEL=gpt-oss:latest
OPENAI_EMBEDDING_MODEL=qwen3-embedding:0.6b
EMBEDDING_DIM=1024
```

**Run (Docker)**

```powershell
docker compose up -d
docker compose exec app python -m scripts.ingest_docs   # first time, and after changing docs/
```

Open http://127.0.0.1:8000/docs. Stop with `docker compose down` (your data is kept).

**Run (API on your PC, database in Docker)**

```powershell
.venv\Scripts\activate
docker compose stop app      # frees port 8000
docker compose up -d db
python -m scripts.ingest_docs
uvicorn app.main:app --reload
```

The terminal stays busy while the server runs. Stop it with Ctrl+C.

**Troubleshooting**

| Error | Fix |
|---|---|
| `Connection refused` / `APIConnectionError` | Check Ollama is running. In Docker, check `DOCKER_OPENAI_BASE_URL`, then `docker compose up -d`. |
| `expected N dimensions, not M` | Set `EMBEDDING_DIM` to M, run `docker compose up -d`, drop the table (below), ingest again. |
| Code change has no effect in Docker | `docker compose up -d --build` |

Drop the table (it is rebuilt from `docs/` on the next ingest):

```powershell
docker compose exec db psql -U vault -d leadqualifier -c "DROP TABLE IF EXISTS doc_chunks;"
```

## Running locally (without Docker)

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
pip install -r requirements.txt
cp .env.example .env            # then edit .env and set your real OPENAI_API_KEY
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive Swagger UI.

The `/ask` endpoint needs a running Postgres with pgvector (see Docker section
below) and an ingested knowledge base:

```bash
python -m scripts.ingest_docs
```

## Running everything with Docker Compose

```bash
docker compose up --build
```

This starts Postgres (with the pgvector extension) and the API together. Set
`OPENAI_API_KEY` in your shell (or a `.env` file next to `docker-compose.yml`)
before running it — Compose reads it from the environment.

Then ingest the sample docs into the running Postgres container:

```bash
docker compose exec app python -m scripts.ingest_docs
```

### Refreshing the knowledge base (after editing `docs/`)

The database keeps its own embedded copy of `docs/` — editing a markdown file
does not change what `/ask` returns until you re-ingest. After adding, editing,
or deleting any `docs/*.md`, run this one command:

```bash
docker compose exec app python -m scripts.ingest_docs
```

That's the whole refresh. The script truncates `doc_chunks` first, so re-runs
replace the old content instead of duplicating it. `docker-compose.yml` bind-mounts
`./docs` into the container, so your local edits are visible without rebuilding.
No API restart is needed either: `/ask` queries Postgres on every request.

Running the API locally instead of in Docker? Same command from your venv:

```bash
.venv\Scripts\python -m scripts.ingest_docs
```

You only need `docker compose up --build` again when `Dockerfile`,
`requirements.txt`, or the app code changes — not for doc edits.

## Tests

```bash
pytest -q
```

All LLM calls are mocked in tests (via `monkeypatch` on the router-level
functions), so the suite runs with no API key and no network access. CI
(`.github/workflows/ci.yml`) runs the same suite on every push.

## Deploying

Both routes below need a Postgres+pgvector instance too — Railway and Fly.io
both offer managed Postgres, or use any pgvector-compatible Postgres add-on.

**Railway** (no config file needed — it detects the `Dockerfile`):
1. `railway login`, then `railway init` in this folder.
2. Add a Postgres plugin from the Railway dashboard (or bring your own pgvector-enabled Postgres).
3. `railway variables set OPENAI_API_KEY=... DATABASE_URL=...`
4. `railway up`

**Fly.io** (a starter `fly.toml` is included):
1. `fly launch --no-deploy` to confirm/adjust the app name and region.
2. `fly secrets set OPENAI_API_KEY=... DATABASE_URL=...`
3. `fly deploy`

Both of these require your own Railway/Fly.io account and are left for you to
run — I can prep the config but shouldn't create paid cloud resources or
deployments on your behalf without you driving it.

## Design notes (why it's built this way)

- **Structured outputs** (`/qualify-lead`) use `client.beta.chat.completions.parse`
  with a Pydantic `response_model` — the SDK validates the model's JSON against
  the schema before your code ever sees it.
- **Tool use** (`/qualify-lead/with-tools`, `/research-lead`) follows the same
  loop every agent framework builds on: call the model with `tools=[...]`, and
  if it responds with `tool_calls`, execute them locally, append the results as
  `role: "tool"` messages, and call the model again. Repeat until it stops
  asking for tools, then ask for the final structured answer.
- **RAG is hand-built**, not a framework: chunk -> embed -> store in pgvector ->
  cosine-similarity search -> stuff the top chunks into the prompt -> ask the
  model to answer only from that context and cite sources.
- **Secrets** only ever come from environment variables (`app/config.py`), never
  from code — `.env` is git-ignored, `.env.example` documents what's needed.
