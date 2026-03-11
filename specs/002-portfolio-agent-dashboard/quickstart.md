# Quickstart: Portfolio Agent Dashboard

## 1. Prepare the environment

1. Create and activate a Python 3.12 virtual environment.
2. Install the planned dependencies:
   - `streamlit`
   - `openai`
   - `pandas`
   - `duckdb`
   - `pydantic`
   - `pytest`
3. Configure application secrets for:
   - LLM provider API key and base URL
   - Fixed model identifier
   - Internal authentication settings

## 2. Start the application

1. Launch the Streamlit entrypoint:

   ```bash
   streamlit run ma_dashboard.py
   ```

2. Sign in as an authenticated internal user.

## 3. Run the main workflow

1. Upload a portfolio package containing one or more companies.
2. Review validation feedback and confirm the upload is available.
3. Select one or more companies from the normalized dataset.
4. Select variables from the shared commentary variable catalog.
5. Review the generated dashboard views.
6. Trigger commentary generation explicitly.
7. Compare the three persona outputs side by side.

## 4. Verify the expected MVP behavior

- Single-company and multi-company uploads both become selectable.
- Dashboard filters update the visible scope without triggering commentary automatically.
- Manual commentary requests run the Chief Actuary, Legal & Compliance Officer, and Fraud Investigator
  personas.
- Sequential mode is the default execution path; bounded parallel mode is available when enabled.
- Partial-data warnings and persona failures remain visible without losing successful outputs.

## 5. Run validation checks

1. Execute unit and integration tests:

   ```bash
   pytest
   ```

2. Run targeted contract and Streamlit state-flow tests as they are added under `tests/contract/` and
   `tests/integration/`.
