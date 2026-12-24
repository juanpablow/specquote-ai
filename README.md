# SpecQuote AI

Reads an industrial pump RFQ (PDF), extracts its technical requirements with evidence, and checks them against a product catalog using deterministic rules.

> Work in progress. Only the project skeleton and health checks exist today; the pipeline below is the target design. All RFQs and products will be fictional.

## Target pipeline

```mermaid
flowchart LR
    PDF[RFQ PDF] --> LLM[LLM extraction]
    LLM --> V[Schema, units and evidence checks]
    V --> R[Deterministic rules]
    R -->|FAIL| X[Rejected with reason]
    R -->|UNKNOWN| H[Human review]
    R -->|PASS| C[Compatible]
    H --> K[pgvector ranking]
    C --> K
```

The LLM never decides compatibility. See [ADR 0001](docs/adr/0001-deterministic-compatibility.md).

## Run locally

Requires [uv](https://docs.astral.sh/uv/) and Docker.

```bash
make setup      # creates .env if missing; set POSTGRES_PASSWORD before the first run
make dev        # database + API at http://localhost:8000/docs
make test       # unit tests
make test-all   # includes database tests
```

## Layout

| Path | Purpose |
|---|---|
| `backend/src/specquote/domain` | Requirement and product models, units |
| `backend/src/specquote/extraction` | PDF parsing, LLM call, evidence checks |
| `backend/src/specquote/rules` | Compatibility rules |
| `backend/src/specquote/catalog` | Product storage and ranking |
| `backend/src/specquote/api` | HTTP routes |
| `data` | Fictional RFQs, expected results and catalog |
| `evals` | Extraction and matching evaluation |
