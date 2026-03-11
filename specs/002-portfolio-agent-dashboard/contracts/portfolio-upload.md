# Contract: Portfolio Upload

## Purpose

Define the normalized upload contract for portfolio data entering the dashboard workflow.

## Input Rules

- The upload MUST be initiated by an authenticated internal user.
- A single upload MAY contain one company or multiple companies.
- Every upload MUST resolve to one portfolio package with one or more company records.
- Unsupported file types, oversized files, or structurally invalid payloads MUST be rejected before the
  upload becomes available for dashboarding.

## Normalized Upload Shape

```json
{
  "upload_id": "string",
  "source_name": "string",
  "uploaded_by": "string",
  "uploaded_at": "datetime",
  "portfolio": {
    "portfolio_name": "string",
    "schema_version": "string",
    "companies": [
      {
        "company_id": "string",
        "company_name": "string",
        "attributes": {},
        "variables": {},
        "data_quality_status": "complete|partial|insufficient"
      }
    ]
  },
  "validation_summary": {
    "status": "validated|rejected",
    "warnings": [],
    "errors": []
  }
}
```

## Validation Contract

- `portfolio.companies` MUST contain at least one company.
- Every `company_id` in the upload MUST be unique.
- `variables` MUST map only to keys from the shared commentary variable catalog.
- Rejected uploads MUST expose blocking validation errors to the analyst.
- Partially valid uploads MAY proceed only when at least one company can be normalized safely.

## Output Semantics

- A validated upload becomes selectable in portfolio and company filters.
- A rejected upload MUST remain unavailable for dashboard generation.
- Validation warnings MUST remain visible to the analyst for audit and troubleshooting.
