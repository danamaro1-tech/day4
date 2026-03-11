# Implementation Plan: Portfolio Agent Dashboard

**Branch**: `002-portfolio-agent-dashboard` | **Date**: 2026-03-11 | **Spec**: `C:\Users\danam\bootcamp\day4\specs\002-portfolio-agent-dashboard\spec.md`
**Input**: Feature specification from `C:\Users\danam\bootcamp\day4\specs\002-portfolio-agent-dashboard\spec.md`

## Summary

Build an internal Streamlit dashboard that ingests portfolio uploads containing one or many companies,
normalizes them into a shared analytical model, and generates clean dashboard views plus manual-refresh
commentary from three fixed personas: Chief Actuary, Legal & Compliance Officer, and Fraud
Investigator. The implementation uses a layered Python app, OpenAI-compatible LLM access, nested
dictionary state for portfolio content, and a sequential-first commentary pipeline with bounded parallel
execution available when needed.

## Technical Context

**Language/Version**: Python 3.12  
**Primary Dependencies**: Streamlit, OpenAI Python SDK, pandas, DuckDB, Pydantic  
**Storage**: Local file uploads, normalized Parquet extracts, nested dictionaries in app state, and
DuckDB for analytical querying  
**Testing**: pytest, Streamlit AppTest, mocked LLM/service integration tests  
**Target Platform**: Internal desktop web app accessed through a browser on analyst workstations  
**Project Type**: Single-project Streamlit web application  
**Performance Goals**: Initial upload-to-dashboard flow under 3 minutes; filter updates under 2
seconds for cached datasets; persona commentary returned within 60 seconds for three-agent runs under
normal provider conditions  
**Constraints**: Internal authenticated users only; manual commentary refresh; shared variable catalog
across companies; support single-company and multi-company uploads from the first release; comply with
Streamlit UI and OpenAI SDK constitution requirements  
**Scale/Scope**: MVP supports tens of portfolio uploads, hundreds of companies across uploads, a fixed
catalog of commentary variables, and exactly three personas per commentary run

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

### Pre-Research Gate

- **Principle I - Streamlit UI & Visual Comparison**: PASS. The plan keeps Streamlit as the local web
  interface and uses column-based comparison views for side-by-side dashboard and persona output
  review.
- **Principle II - Standardized LLM Integration**: PASS. LLM access is routed through the OpenAI Python
  SDK with provider configuration via `base_url`, `api_key`, and fixed model identifiers.
- **Principle III - Data Management via Nested Dictionaries**: PASS. Uploaded portfolio content is
  normalized into nested dictionaries for application state before dashboard rendering and commentary
  generation.
- **Principle IV - Flexible Execution Strategy**: PASS. Commentary execution defaults to sequential mode
  and includes bounded parallel persona execution as an explicit capability.
- **Governance**: PASS. The plan includes authentication, upload validation, observability, and manual
  refresh controls to support reviewable, compliant internal usage.

### Post-Design Gate

- **Principle I - Streamlit UI & Visual Comparison**: PASS. `ma_dashboard.py` remains the Streamlit
  entrypoint and the design keeps comparative outputs in reusable column layouts.
- **Principle II - Standardized LLM Integration**: PASS. Contracts and data model keep persona prompts
  server-side and provider integration behind one OpenAI SDK service.
- **Principle III - Data Management via Nested Dictionaries**: PASS. The data model preserves nested
  portfolio structures for uploads, company records, variables, and persona outputs.
- **Principle IV - Flexible Execution Strategy**: PASS. The commentary contract explicitly supports both
  sequential and bounded parallel execution paths.
- **Governance**: PASS. No constitutional violations require exception handling or amendment.

## Project Structure

### Documentation (this feature)

```text
specs/002-portfolio-agent-dashboard/
├── plan.md
├── research.md
├── data-model.md
├── quickstart.md
├── contracts/
│   ├── commentary-run.md
│   └── portfolio-upload.md
└── tasks.md
```

### Source Code (repository root)

```text
ma_dashboard.py
src/
└── portfolio_agent_dashboard/
    ├── auth.py
    ├── app_state.py
    ├── config.py
    ├── models/
    │   ├── portfolio.py
    │   └── commentary.py
    ├── services/
    │   ├── ingest.py
    │   ├── analytics.py
    │   ├── commentary.py
    │   └── validation.py
    └── ui/
        ├── upload_page.py
        ├── dashboard_page.py
        └── commentary_page.py

tests/
├── contract/
├── integration/
└── unit/
```

**Structure Decision**: Use a single-project Streamlit application with `ma_dashboard.py` as the UI
entrypoint and `src/portfolio_agent_dashboard/` for testable business logic. This matches the
constitution's Streamlit requirement while keeping ingestion, analytics, authentication, and commentary
services isolated from the UI layer.

## Complexity Tracking

No constitutional violations or justified complexity exceptions identified.
