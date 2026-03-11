# Research: Portfolio Agent Dashboard

## Decision 1: Use a layered Streamlit application

- **Decision**: Implement the MVP as a Streamlit app with a thin UI layer and separate services for
  ingestion, analytics, filtering, authentication, and commentary.
- **Rationale**: Streamlit satisfies the constitution, while a layered design keeps rerun-heavy UI logic
  separate from code that must be tested and reused.
- **Alternatives considered**: A single-file Streamlit script was faster to start but harder to test;
  a separate frontend/backend stack added complexity that the internal MVP does not need.

## Decision 2: Normalize uploads into nested dictionaries plus analytical tables

- **Decision**: Convert every upload into a canonical nested dictionary model for application state and
  derive analytical tables persisted as Parquet for dashboard queries.
- **Rationale**: This preserves raw portfolio structure for persona context while giving fast,
  repeatable access patterns for dashboards and filters.
- **Alternatives considered**: Keeping everything only in session state risks data loss on reruns;
  storing all content only in a database is unnecessary for the initial scale.

## Decision 3: Use DuckDB for dashboard analytics

- **Decision**: Query normalized Parquet extracts through DuckDB for dashboard metrics, drilldowns, and
  company/variable filtering.
- **Rationale**: DuckDB provides analytical performance without adding warehouse infrastructure and works
  naturally with pandas-driven Streamlit apps.
- **Alternatives considered**: Pure pandas filtering is workable for tiny datasets but becomes harder to
  maintain; a managed warehouse is more powerful but premature for the MVP.

## Decision 4: Keep personas fixed and commentary manual

- **Decision**: Use exactly three fixed personas defined server-side and require an explicit analyst
  action to generate or refresh commentary.
- **Rationale**: Fixed personas improve comparability and auditability, while manual refresh controls
  cost, avoids accidental reruns, and keeps analysts in charge of when model outputs are produced.
- **Alternatives considered**: Editable prompts introduce governance risk; auto-refresh on every filter
  change creates noisy, expensive behavior.

## Decision 5: Default to sequential commentary, allow bounded parallel mode

- **Decision**: Run persona calls sequentially by default and allow bounded parallel execution for the
  three independent personas when lower latency is needed.
- **Rationale**: Sequential runs are simpler to debug and observe; bounded parallelism still satisfies
  the constitution's flexibility requirement without opening the door to uncontrolled provider bursts.
- **Alternatives considered**: Always-parallel execution reduces wall-clock time but increases rate-limit
  and failure-handling complexity; always-sequential can feel slow during analyst reviews.

## Decision 6: Use OpenAI SDK with provider configuration

- **Decision**: Access DeepSeek or another compatible provider through the OpenAI Python SDK, with
  provider-specific `base_url`, `api_key`, model name, timeout, and retry settings in configuration.
- **Rationale**: One SDK path reduces integration surface area and keeps provider swaps low-friction.
- **Alternatives considered**: Provider-specific SDKs and raw HTTP calls add more maintenance burden for
  the same MVP outcome.

## Decision 7: Require internal authentication

- **Decision**: Restrict the MVP to authenticated internal users, ideally through an organizational OIDC
  identity provider.
- **Rationale**: Uploaded portfolio information and generated commentary are business-sensitive, and the
  spec explicitly limits access to internal authenticated users.
- **Alternatives considered**: Anonymous access conflicts with the clarified scope; password-only gates
  are weaker operationally.

## Decision 8: Enforce strict upload validation and lineage

- **Decision**: Validate file type, size, schema completeness, and company-level mapping on upload, and
  record who uploaded what and when.
- **Rationale**: File upload is the highest-risk workflow in the feature, and dashboard credibility
  depends on trustworthy ingestion and traceability.
- **Alternatives considered**: Loose validation speeds prototyping but increases security, data-quality,
  and debugging risk.

## Decision 9: Test the MVP in three layers

- **Decision**: Use unit tests for transformation and prompt logic, integration tests for ingest and
  commentary services, and Streamlit AppTest flows for UI state and manual commentary refresh behavior.
- **Rationale**: The highest-risk failures are in parsing, state transitions, and LLM orchestration,
  not in static rendering alone.
- **Alternatives considered**: Browser-only end-to-end testing is slower and less deterministic; no UI
  automation is too risky for a Streamlit app.

## Decision 10: Add basic observability from the start

- **Decision**: Log upload attempts, validation failures, persona run status, execution mode, latency,
  and provider request identifiers.
- **Rationale**: Internal analyst tools still need traceability and supportability, especially when
  upload quality and external LLM calls can fail independently.
- **Alternatives considered**: Minimal logging is easier initially but makes triage and compliance review
  harder.
