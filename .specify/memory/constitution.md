<!-- 
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- Modified principles: Initialized principles based on Streamlit Dashboard requirements.
- Added sections: Core Principles (Streamlit UI, LLM Integration, Data Management, Execution Strategy), Governance.
- Removed sections: N/A
- Templates requiring updates: 
  - ⚠ pending: Validation of templates across .specify/templates (no changes inherently required for new constitution).
- Follow-up TODOs: TODO(RATIFICATION_DATE): Confirm initial date of project creation.
-->

# Streamlit LLM Dashboard Constitution

## Core Principles

### I. Streamlit UI & Visual Comparison
The application MUST use Streamlit for its local web interface. Visual output MUST be structured in columns to allow side-by-side comparison of different LLM outputs.

### II. Standardized LLM Integration
The project MUST interact with LLM APIs (e.g., DeepSeek) utilizing the standard OpenAI SDK client to ensure consistency and modularity across different providers.

### III. Data Management via Nested Dictionaries
Content sourced from Markdown files MUST be structured and loaded into dictionaries of dictionaries within the Python backend before processing.

### IV. Flexible Execution Strategy
The system MUST support both sequential and parallel execution modes for running LLM predictions to optimize performance and comparison flows.

## Governance

This Constitution supersedes all other practices. Amendments require documentation, approval, and a migration plan.
All pull requests and code reviews MUST verify compliance with these core principles. Any deviation (e.g., using a different UI framework) requires a formal amendment.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE) | **Last Amended**: 2026-03-11