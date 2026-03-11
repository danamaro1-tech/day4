# Tasks: Portfolio Agent Dashboard

**Input**: Design documents from `/specs/002-portfolio-agent-dashboard/`  
**Prerequisites**: `plan.md`, `spec.md`, `research.md`, `data-model.md`, `contracts/`

**Tests**: No explicit TDD or test-first requirement in the feature spec; implementation tasks below focus on delivering independently testable increments.

**Organization**: Tasks are grouped by user story to enable independent implementation and validation.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (`US1`, `US2`, `US3`, `US4`)
- Every task includes an exact file path

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Create the project scaffold and local runtime configuration for the Streamlit app.

- [x] T001 Create dependency manifest in `requirements.txt`
- [x] T002 Create Streamlit entrypoint scaffold in `ma_dashboard.py`
- [x] T003 [P] Create package root in `src/portfolio_agent_dashboard/__init__.py`
- [x] T004 [P] Create secrets template in `.streamlit/secrets.toml.example`
- [x] T005 [P] Create package module markers in `src/portfolio_agent_dashboard/models/__init__.py`, `src/portfolio_agent_dashboard/services/__init__.py`, and `src/portfolio_agent_dashboard/ui/__init__.py`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Build shared infrastructure that blocks all user stories until complete.

**⚠️ CRITICAL**: No user story work can begin until this phase is complete.

- [ ] T006 Implement application settings and provider configuration in `src/portfolio_agent_dashboard/config.py`
- [ ] T007 Implement internal authenticated session helpers in `src/portfolio_agent_dashboard/auth.py`
- [ ] T008 [P] Define upload, company, variable, and snapshot models in `src/portfolio_agent_dashboard/models/portfolio.py`
- [ ] T009 [P] Define persona, agent run, and commentary bundle models in `src/portfolio_agent_dashboard/models/commentary.py`
- [ ] T010 Implement shared session and selector state management in `src/portfolio_agent_dashboard/app_state.py`
- [ ] T011 Establish authenticated page routing and shared navigation in `ma_dashboard.py`

**Checkpoint**: Foundation ready - user story work can begin.

---

## Phase 3: User Story 1 - Upload portfolio information for analysis (Priority: P1) 🎯 MVP

**Goal**: Let analysts upload single-company and multi-company portfolio packages, validate them, and make them available for downstream analysis.

**Independent Test**: Upload one or more portfolio information sets and confirm the application stores them as separate analysis candidates ready for dashboard generation.

### Implementation for User Story 1

- [ ] T012 [US1] Implement upload validation rules and analyst-facing error mapping in `src/portfolio_agent_dashboard/services/validation.py`
- [ ] T013 [US1] Implement upload normalization, nested dictionary assembly, and lineage capture in `src/portfolio_agent_dashboard/services/ingest.py`
- [ ] T014 [US1] Build the upload and validation workflow UI in `src/portfolio_agent_dashboard/ui/upload_page.py`
- [ ] T015 [US1] Wire validated upload persistence and availability into `ma_dashboard.py`

**Checkpoint**: User Story 1 is independently functional when uploads become selectable analysis candidates.

---

## Phase 4: User Story 2 - Generate dashboards that support agent commentary (Priority: P2)

**Goal**: Generate dashboard snapshots and persona commentary views from uploaded portfolio data.

**Independent Test**: Upload a portfolio, generate dashboards, and confirm the resulting views surface portfolio information that can support commentary from the selected agent set.

### Implementation for User Story 2

- [ ] T016 [US2] Implement dashboard metric computation and snapshot generation in `src/portfolio_agent_dashboard/services/analytics.py`
- [ ] T017 [US2] Implement fixed-persona orchestration, OpenAI SDK integration, and execution-mode handling in `src/portfolio_agent_dashboard/services/commentary.py`
- [ ] T018 [P] [US2] Build dashboard comparison views in `src/portfolio_agent_dashboard/ui/dashboard_page.py`
- [ ] T019 [P] [US2] Build side-by-side persona commentary views in `src/portfolio_agent_dashboard/ui/commentary_page.py`
- [ ] T020 [US2] Connect snapshot generation and commentary rendering in `ma_dashboard.py`

**Checkpoint**: User Story 2 is independently functional when dashboards and three-persona commentary can be generated from uploaded data.

---

## Phase 5: User Story 3 - Filter companies and commentary variables (Priority: P3)

**Goal**: Let analysts isolate companies, apply the shared variable catalog, and control commentary refresh explicitly.

**Independent Test**: Select a single company and a subset of variables, then confirm the application limits the dashboard and agent-supporting view to that chosen scope.

### Implementation for User Story 3

- [ ] T021 [US3] Add company scope selection and guard rails for partial data in `src/portfolio_agent_dashboard/app_state.py`
- [ ] T022 [US3] Add shared variable catalog filtering controls in `src/portfolio_agent_dashboard/ui/dashboard_page.py`
- [ ] T023 [US3] Enforce manual commentary refresh and stale-result messaging in `src/portfolio_agent_dashboard/ui/commentary_page.py`
- [ ] T024 [US3] Synchronize company and variable scope across pages in `ma_dashboard.py`

**Checkpoint**: User Story 3 is independently functional when scope changes update dashboards without unintended commentary regeneration.

---

## Phase 6: User Story 4 - Use a clean web interface during review sessions (Priority: P4)

**Goal**: Deliver a clean, readable, meeting-ready interface across upload, dashboard, and commentary workflows.

**Independent Test**: Open the web application on a standard desktop screen and confirm the layout is easy to scan, visually organized, and free of clutter.

### Implementation for User Story 4

- [ ] T025 [US4] Create shared clean-layout helpers and visual tokens in `src/portfolio_agent_dashboard/ui/layout.py`
- [ ] T026 [US4] Apply clean upload, validation, empty, and error states in `src/portfolio_agent_dashboard/ui/upload_page.py`
- [ ] T027 [US4] Apply clean dashboard layout, hierarchy, and comparison spacing in `src/portfolio_agent_dashboard/ui/dashboard_page.py`
- [ ] T028 [US4] Apply readable persona comparison styling and status presentation in `src/portfolio_agent_dashboard/ui/commentary_page.py`
- [ ] T029 [US4] Refine top-level page framing and layout composition in `ma_dashboard.py`

**Checkpoint**: User Story 4 is independently functional when the end-to-end interface remains clean and readable during analyst review sessions.

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improve supportability, documentation, and final readiness across all stories.

- [ ] T030 [P] Add structured observability for uploads and persona runs in `src/portfolio_agent_dashboard/services/ingest.py` and `src/portfolio_agent_dashboard/services/commentary.py`
- [ ] T031 [P] Document final analyst workflow and environment setup in `specs/002-portfolio-agent-dashboard/quickstart.md`
- [ ] T032 Run end-to-end quickstart validation and capture any required adjustments in `specs/002-portfolio-agent-dashboard/quickstart.md`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Phase 1: Setup** - No dependencies; can start immediately
- **Phase 2: Foundational** - Depends on Phase 1; blocks all user stories
- **Phase 3: US1** - Depends on Phase 2
- **Phase 4: US2** - Depends on US1 because dashboards require validated uploaded data
- **Phase 5: US3** - Depends on US2 because scope filters operate on dashboard and commentary surfaces
- **Phase 6: US4** - Depends on US1, US2, and US3 so the clean design is applied to real workflows
- **Phase 7: Polish** - Depends on all desired user stories being complete

### User Story Dependencies

- **US1 (P1)**: Starts after Foundational; no dependency on other user stories
- **US2 (P2)**: Starts after US1; relies on normalized uploads and available portfolio selections
- **US3 (P3)**: Starts after US2; relies on dashboard snapshots and commentary views being present
- **US4 (P4)**: Starts after US1-US3; refines the full analyst experience without changing scope rules

### Parallel Opportunities

- `T003`, `T004`, and `T005` can run in parallel during Setup
- `T008` and `T009` can run in parallel during Foundational work
- `T018` and `T019` can run in parallel once `T016` and `T017` define dashboard and commentary contracts
- `T030` and `T031` can run in parallel during Polish

---

## Parallel Example: User Story 1

```bash
Task: "Implement upload validation rules and analyst-facing error mapping in src/portfolio_agent_dashboard/services/validation.py"
Task: "Implement upload normalization, nested dictionary assembly, and lineage capture in src/portfolio_agent_dashboard/services/ingest.py"
```

## Parallel Example: User Story 2

```bash
Task: "Build dashboard comparison views in src/portfolio_agent_dashboard/ui/dashboard_page.py"
Task: "Build side-by-side persona commentary views in src/portfolio_agent_dashboard/ui/commentary_page.py"
```

## Parallel Example: User Story 3

```bash
Task: "Add company scope selection and guard rails for partial data in src/portfolio_agent_dashboard/app_state.py"
Task: "Add shared variable catalog filtering controls in src/portfolio_agent_dashboard/ui/dashboard_page.py"
```

## Parallel Example: User Story 4

```bash
Task: "Apply clean dashboard layout, hierarchy, and comparison spacing in src/portfolio_agent_dashboard/ui/dashboard_page.py"
Task: "Apply readable persona comparison styling and status presentation in src/portfolio_agent_dashboard/ui/commentary_page.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. Validate that single-company and multi-company uploads become selectable analysis candidates

### Incremental Delivery

1. Complete Setup + Foundational to establish the authenticated Streamlit shell
2. Deliver US1 to unlock upload and normalization
3. Deliver US2 to add dashboards and persona commentary generation
4. Deliver US3 to add scoped filtering and manual commentary refresh control
5. Deliver US4 to polish the analyst-facing experience across all workflows
6. Finish Polish tasks for observability and documentation

### Parallel Team Strategy

1. One developer completes app shell and authentication while another prepares models during Phase 2
2. After US1, one developer can focus on analytics while another builds dashboard and commentary UI for US2
3. After US2, one developer can implement selector state while another refines clean layout components for US4

---

## Notes

- All tasks use the required checklist format with task ID, optional parallel marker, and exact file paths
- User story tasks are grouped so each phase maps directly to one independently verifiable increment
- MVP scope is Phase 3 / User Story 1 only
- Story dependencies are explicit where later stories build on earlier functional surfaces
