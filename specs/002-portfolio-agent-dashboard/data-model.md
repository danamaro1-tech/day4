# Data Model: Portfolio Agent Dashboard

## Overview

The MVP data model supports portfolio uploads that may contain one or many companies, a shared variable
catalog, dashboard-ready analytical snapshots, and commentary runs for three fixed personas.

## Entities

### 1. Portfolio Upload

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `upload_id` | string | Yes | Unique identifier for the upload event |
| `source_name` | string | Yes | Analyst-visible name of the uploaded portfolio package |
| `uploaded_by` | string | Yes | Authenticated internal user who uploaded the data |
| `uploaded_at` | datetime | Yes | Upload timestamp |
| `company_count` | integer | Yes | Number of companies detected in the upload |
| `ingest_status` | enum | Yes | Current lifecycle state of the upload |
| `raw_artifact_path` | string | Yes | Location of original uploaded files |
| `normalized_payload` | object | Yes | Canonical nested dictionary representation of the upload |
| `validation_summary` | object | Yes | Validation outcomes, warnings, and blocking errors |
| `schema_version` | string | Yes | Version of the normalized portfolio schema |

**Validation rules**
- `upload_id` MUST be unique.
- `company_count` MUST be greater than or equal to 1.
- `normalized_payload` MUST preserve the original upload as one portfolio containing one or many
  companies.
- `ingest_status` MUST be one of `uploaded`, `validated`, `rejected`, or `available`.

### 2. Company Record

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `company_id` | string | Yes | Unique company identifier within the normalized dataset |
| `upload_id` | string | Yes | Parent portfolio upload identifier |
| `company_name` | string | Yes | Display name used in selectors and dashboards |
| `portfolio_name` | string | Yes | Portfolio grouping label inherited from the upload |
| `attributes` | object | Yes | Canonical business attributes mapped from the upload |
| `available_variables` | array[string] | Yes | Shared variables that can be shown for this company |
| `data_quality_status` | enum | Yes | Indicates whether the company has enough data for dashboarding |

**Validation rules**
- `company_id` MUST be unique across the normalized analytical dataset.
- `upload_id` MUST reference an existing Portfolio Upload.
- `available_variables` MUST be keys from the shared variable catalog only.
- `data_quality_status` MUST be one of `complete`, `partial`, or `insufficient`.

### 3. Commentary Variable Catalog Entry

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `variable_key` | string | Yes | Canonical identifier for a commentary variable |
| `label` | string | Yes | Analyst-facing display label |
| `description` | string | Yes | Explanation of what the variable measures |
| `category` | string | Yes | Grouping used in filter UI and dashboard sections |
| `required_metrics` | array[string] | Yes | Metrics needed to populate the variable |
| `is_active` | boolean | Yes | Whether the variable is selectable in the MVP |

**Validation rules**
- `variable_key` MUST be unique.
- The catalog MUST be shared across all companies in the MVP.
- Inactive variables MUST NOT appear in the selector UI.

### 4. Dashboard Snapshot

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `snapshot_id` | string | Yes | Unique identifier for a generated dashboard state |
| `upload_id` | string | Yes | Portfolio upload backing the snapshot |
| `selected_company_ids` | array[string] | Yes | Companies in scope for the rendered dashboard |
| `selected_variable_keys` | array[string] | Yes | Variables in scope for the rendered dashboard |
| `generated_at` | datetime | Yes | Snapshot generation time |
| `metric_payload` | object | Yes | Aggregated dashboard metrics and comparison values |
| `snapshot_status` | enum | Yes | Completeness of the snapshot |

**Validation rules**
- Every `selected_company_id` MUST reference an existing Company Record.
- Every `selected_variable_key` MUST reference an active catalog entry.
- `snapshot_status` MUST be one of `complete`, `partial`, or `empty`.

### 5. Agent Persona

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `persona_key` | string | Yes | Canonical identifier for the persona |
| `display_name` | string | Yes | Analyst-facing persona name |
| `prompt_version` | string | Yes | Version label for the fixed persona prompt |
| `source_reference` | string | Yes | Reference back to `personas.md` |
| `is_enabled` | boolean | Yes | Whether the persona is active in the MVP |

**Validation rules**
- Enabled personas MUST be exactly `chief-actuary`, `legal-compliance-officer`, and
  `fraud-investigator`.

### 6. Agent Run

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `run_id` | string | Yes | Unique identifier for a persona execution |
| `snapshot_id` | string | Yes | Dashboard snapshot used as commentary context |
| `persona_key` | string | Yes | Persona being executed |
| `execution_mode` | enum | Yes | `sequential` or `parallel` |
| `requested_by` | string | Yes | Authenticated user who triggered the run |
| `requested_at` | datetime | Yes | Time the analyst requested commentary |
| `status` | enum | Yes | Run lifecycle state |
| `content` | text | No | Returned persona commentary |
| `error_message` | text | No | Failure detail when the run is unsuccessful |
| `request_id` | string | No | Provider request identifier for tracing |
| `duration_ms` | integer | No | Measured execution time |

**Validation rules**
- `status` MUST be one of `queued`, `running`, `completed`, or `failed`.
- `execution_mode` MUST be `sequential` or `parallel`.
- `content` is required when `status = completed`.
- `error_message` is required when `status = failed`.

### 7. Commentary Bundle

| Field | Type | Required | Description |
|------|------|----------|-------------|
| `bundle_id` | string | Yes | Identifier for the grouped commentary result |
| `snapshot_id` | string | Yes | Shared snapshot for all persona runs in the bundle |
| `run_ids` | array[string] | Yes | Associated Agent Runs |
| `bundle_status` | enum | Yes | Aggregate status for the analyst-visible commentary set |
| `generated_at` | datetime | Yes | Completion time of the bundle |
| `missing_personas` | array[string] | Yes | Personas not available due to failure or omission |

**Validation rules**
- `run_ids` MUST contain between 1 and 3 run identifiers.
- `bundle_status` MUST be one of `complete`, `partial`, or `failed`.
- `missing_personas` MUST be empty only when `bundle_status = complete`.

## Relationships

- One **Portfolio Upload** contains one or many **Company Records**.
- One **Company Record** is filtered through the shared **Commentary Variable Catalog**.
- One **Dashboard Snapshot** references one Portfolio Upload and one or many Company Records.
- One **Dashboard Snapshot** can trigger up to three **Agent Runs**, one per enabled persona.
- One **Commentary Bundle** groups the Agent Runs for a single analyst-triggered commentary request.

## State Transitions

### Portfolio Upload Lifecycle

`uploaded` -> `validated` -> `available`

`uploaded` -> `rejected`

- Uploads begin in `uploaded`.
- Validation moves an upload to `validated` or `rejected`.
- Successfully normalized uploads move to `available` and become selectable in the UI.

### Agent Run Lifecycle

`queued` -> `running` -> `completed`

`queued` -> `running` -> `failed`

- Agent runs are created only after an explicit analyst request.
- A failed run does not block successful runs from other personas from appearing in a partial bundle.

## Identity and Uniqueness Rules

- `upload_id`, `company_id`, `snapshot_id`, `run_id`, and `bundle_id` MUST each be globally unique.
- `company_id` MUST remain stable for the same normalized company within a given upload.
- `variable_key` MUST be canonical and reused everywhere filters, dashboards, and persona prompts refer
  to the same business dimension.
