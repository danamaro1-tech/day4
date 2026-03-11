# Contract: Commentary Run

## Purpose

Define the request and result contract for manual persona commentary generation.

## Request Rules

- Commentary generation MUST be triggered only by explicit analyst action.
- The request MUST reference an existing dashboard snapshot.
- The request MUST use the fixed MVP personas: Chief Actuary, Legal & Compliance Officer, and Fraud
  Investigator.
- The execution mode MUST be either `sequential` or `parallel`.

## Request Shape

```json
{
  "snapshot_id": "string",
  "requested_by": "string",
  "execution_mode": "sequential|parallel",
  "personas": [
    "chief-actuary",
    "legal-compliance-officer",
    "fraud-investigator"
  ]
}
```

## Result Shape

```json
{
  "bundle_id": "string",
  "snapshot_id": "string",
  "bundle_status": "complete|partial|failed",
  "runs": [
    {
      "persona_key": "string",
      "status": "queued|running|completed|failed",
      "content": "string",
      "error_message": "string|null",
      "request_id": "string|null",
      "duration_ms": 0
    }
  ],
  "missing_personas": []
}
```

## Execution Contract

- Sequential mode MUST execute personas one after another.
- Parallel mode MUST cap execution to the three independent persona calls in a single request.
- Failed persona runs MUST NOT erase successful persona outputs from the same bundle.
- Partial results MUST identify which personas are missing or failed.
- Commentary outputs MUST remain tied to the selected snapshot so analysts can see when outputs are
  stale relative to new filters or uploads.
