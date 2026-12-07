# Graph Report - lead-qualifier-api  (2026-12-07)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 241 nodes · 390 edges · 20 communities (13 shown, 7 thin omitted)
- Extraction: 91% EXTRACTED · 9% INFERRED · 0% AMBIGUOUS · INFERRED: 35 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7fcb1cef`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- API Endpoints and Agent Loop
- Architecture and Design Docs
- Chunking and Vector Storage
- LLM Configuration and RAG QA
- Lead Qualification Endpoints
- Docker Compose App Services
- CI Workflow
- Docker Compose Database
- Product and Refund Policies
- Python Dependencies
- Origin of the Word Robot
- Agent Package Init
- Fun Fact: Honey
- Fun Fact: Lightning
- Scripts Package Init
- something.md
- company_profile.md
- Informal Complaint about Office Noise and Frequent Birthdays

## God Nodes (most connected - your core abstractions)
1. `get_client()` - 12 edges
2. `Lead Qualifier API Code Documentation` - 12 edges
3. `QualifyResponse` - 11 edges
4. `Retrieve-Augment-Generate Pipeline for /ask` - 11 edges
5. `qualify_lead_with_tools()` - 10 edges
6. `AskResponse` - 9 edges
7. `ResearchLeadResponse` - 9 edges
8. `ToolQualifyResponse` - 9 edges
9. `ask()` - 9 edges
10. `Project Study Guide` - 9 edges

## Surprising Connections (you probably didn't know these)
- `pgvector Cosine Retrieval` --references--> `search()`  [INFERRED]
  PROJECT_STUDY_GUIDE.md → app/rag/store.py
- `Lazy OpenAI Client via app.llm.get_client()` --references--> `get_client()`  [EXTRACTED]
  CLAUDE.md → app/llm.py
- `Retrieve-Augment-Generate Pipeline for /ask` --references--> `ask()`  [EXTRACTED]
  CODE_DOCUMENTATION.md → app/rag/qa.py
- `/qualify-lead Structured Scoring` --references--> `qualify_lead()`  [EXTRACTED]
  CODE_DOCUMENTATION.md → app/llm.py
- `Two Separate Copies of the Tool Loop` --references--> `research_lead()`  [EXTRACTED]
  CLAUDE.md → app/agent/loop.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Refund entitlement combines purchase age, annual-contract remainder, MSA precedence and processing rules** — docs_refund_policy_refund_policy, docs_refund_policy_prorated_refund, docs_refund_policy_master_service_agreement, docs_refund_policy_refund_request [EXTRACTED 1.00]
- **RAG Ingest and Query Flow** — code_documentation_chunking_overlap, project_study_guide_pgvector_retrieval, code_documentation_grounded_prompt, readme_knowledge_base_refresh [INFERRED 0.85]

## Communities (20 total, 7 thin omitted)

### Community 0 - "API Endpoints and Agent Loop"
Cohesion: 0.07
Nodes (24): CLAUDE.md Repository Guidance, Lazy OpenAI Client via app.llm.get_client(), CLAUDE.md Repository Guidance, Lead Qualifier API Code Documentation, Bilingual (EN/ID) Code Documentation, Source:Index Citation Tagging, Environment-Only Configuration (app/config.py), ingest_docs Ingestion Pipeline (+16 more)

### Community 1 - "Architecture and Design Docs"
Cohesion: 0.10
Nodes (15): _AgentFinalAnswer, research_lead(), _search_company_info(), health(), AskRequest, AskResponse, Citation, ResearchLeadRequest (+7 more)

### Community 2 - "Chunking and Vector Storage"
Cohesion: 0.10
Nodes (9): get_client(), _lookup_company_firmographics(), embed_texts(), ask(), get_connection(), init_schema(), insert_chunks(), search() (+1 more)

### Community 3 - "LLM Configuration and RAG QA"
Cohesion: 0.21
Nodes (11): qualify_lead(), qualify_lead_with_tools(), QualifyRequest, QualifyResponse, ToolQualifyResponse, qualify_lead_endpoint(), qualify_lead_with_tools_endpoint(), test_qualify_lead() (+3 more)

### Community 4 - "Lead Qualification Endpoints"
Cohesion: 0.12
Nodes (16): environment, healthcheck, image, ports, volumes, POSTGRES_DB, POSTGRES_PASSWORD, POSTGRES_USER (+8 more)

### Community 5 - "Docker Compose App Services"
Cohesion: 0.12
Nodes (15): OPENAI_API_KEY, jobs, test, name, on, pull_request, push, env (+7 more)

### Community 6 - "CI Workflow"
Cohesion: 0.14
Nodes (14): build, depends_on, environment, ports, volumes, condition, db, DATABASE_URL (+6 more)

### Community 7 - "Docker Compose Database"
Cohesion: 0.29
Nodes (4): Chunk, chunk_text(), test_chunk_text_keeps_short_input_as_one_chunk(), test_chunk_text_splits_long_input_into_multiple_chunks()

### Community 8 - "Product and Refund Policies"
Cohesion: 0.20
Nodes (9): Enterprise: unlimited seats, custom enrichment, onboarding, SSO, account manager, 100 requests/minute/key, Enterprise support: 24/7 and 1-hour response SLA for critical issues, Growth: 20 seats, 5,000 enriched leads/month, HubSpot and Salesforce integrations, priority support, 100 requests/minute/key, Standard support: Monday-Friday, 9am-6pm Singapore time, Starter: 3 seats, 500 enriched leads/month, email support, 20 API requests/minute/key, Signed Enterprise Master Service Agreement cancellation terms override the default refund policy, After 30 days: pro-rated refund for remaining months of an annual contract, Refund policy: full refund within 30 days of purchase, no questions asked (+1 more)

### Community 9 - "Python Dependencies"
Cohesion: 0.20
Nodes (10): Unpinned Python application and test dependencies, fastapi, httpx, openai, pgvector, psycopg[binary], pydantic, pytest (+2 more)

### Community 10 - "Origin of the Word Robot"
Cohesion: 0.40
Nodes (4): Whitelist-Tier Ad Account Infrastructure, TikTok, Meta and Google Ads Support, Rasewa, Indonesian and Southeast Asian Advertisers

### Community 11 - "Agent Package Init"
Cohesion: 0.40
Nodes (5): Fun Fact Collection, Honey Never Spoils, Lightning Hotter than the Sun Surface, Octopuses Have Three Hearts, Etymology of "Robot" (Karel Capek, R.U.R.)

### Community 12 - "Fun Fact: Honey"
Cohesion: 1.00
Nodes (3): Karel Čapek: credited in the source with coining robot in R.U.R., R.U.R.: 1920 play, Robot: word derived from Czech robota, meaning forced labor

## Knowledge Gaps
- **29 isolated node(s):** `Deployment on Railway or Fly.io`, `Railway and Fly.io Deployment`, `Docker Compose Stack (pgvector + API)`, `Whitelist-Tier Ad Account Infrastructure`, `TikTok, Meta and Google Ads Support` (+24 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 98 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Retrieve-Augment-Generate Pipeline for /ask` connect `API Endpoints and Agent Loop` to `Chunking and Vector Storage`, `Docker Compose Database`?**
  _High betweenness centrality (0.072) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `QualifyResponse` (e.g. with `qualify_lead()` and `qualify_lead_with_tools()`) actually correct?**
  _`QualifyResponse` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Deployment on Railway or Fly.io`, `Railway and Fly.io Deployment`, `Docker Compose Stack (pgvector + API)` to the rest of the system?**
  _29 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `API Endpoints and Agent Loop` be split into smaller, more focused modules?**
  _Cohesion score 0.07265306122448979 - nodes in this community are weakly interconnected._
- **Why does `ask()` connect `Chunking and Vector Storage` to `API Endpoints and Agent Loop`, `Architecture and Design Docs`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `qualify_lead_with_tools()` (e.g. with `QualifyRequest` and `QualifyResponse`) actually correct?**
  _`qualify_lead_with_tools()` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `Architecture and Design Docs` be split into smaller, more focused modules?**
  _Cohesion score 0.09957325746799431 - nodes in this community are weakly interconnected._