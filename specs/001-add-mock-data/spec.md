# Feature Specification: Add Mock Data to Portfolio Files

**Feature Branch**: `001-add-mock-data`  
**Created**: 2026-03-11  
**Status**: Draft  
**Input**: User description: "adiciona mock data nos ficheiro C:\Users\danam\bootcamp\day4\micro_life.md C:\Users\danam\bootcamp\day4\neo_vida.md C:\Users\danam\bootcamp\day4\titan.md C:\Users\danam\bootcamp\day4\legado_dourado.md C:\Users\danam\bootcamp\day4\corporate_shield.md"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Review enriched portfolio dossiers (Priority: P1)

As an analyst, I want each target portfolio dossier to include realistic mock data so I can review,
compare, and discuss the portfolios without waiting for real production data.

**Why this priority**: The primary value is enabling immediate analysis and demonstration of the
portfolio content using complete sample information.

**Independent Test**: Open each of the five target dossier files and confirm that each one contains
added sample content that can be read and understood on its own.

**Acceptance Scenarios**:

1. **Given** the five target dossier files, **When** an analyst opens any one of them, **Then** the
   file contains added mock data that expands the dossier beyond its original summary.
2. **Given** the full set of target dossier files, **When** an analyst reviews them together,
   **Then** each file presents distinct sample details aligned with its portfolio type.

---

### User Story 2 - Compare portfolios side by side (Priority: P2)

As a reviewer, I want the mock data across the dossiers to be structured consistently so I can compare
key characteristics, anomalies, and risk signals between portfolios.

**Why this priority**: Consistency improves the usefulness of the sample content for comparative
analysis and dashboard demonstrations.

**Independent Test**: Review the five files and confirm that comparable categories of information are
present across dossiers, allowing a side-by-side assessment.

**Acceptance Scenarios**:

1. **Given** two or more enriched dossier files, **When** a reviewer compares them, **Then** the same
   kinds of information can be located in each file without guesswork.
2. **Given** a dossier with portfolio-specific risks, **When** the reviewer reads the mock data,
   **Then** the added content reflects that portfolio's business context rather than generic filler.

---

### User Story 3 - Safely demo non-production content (Priority: P3)

As a presenter, I want the files to use clearly synthetic sample data so I can share and demo them
without exposing real customer or policy information.

**Why this priority**: The feature is only useful if the added content is safe to use in demos,
training, and experimentation.

**Independent Test**: Inspect the added content and confirm it is synthetic, internally coherent, and
free of real personal identifiers.

**Acceptance Scenarios**:

1. **Given** an enriched dossier file, **When** a presenter uses it in a demo, **Then** the content
   reads as plausible sample data and not as real customer records.
2. **Given** the full enriched set, **When** a reviewer checks for sensitive details, **Then** no real
   personal data, account numbers, or uniquely identifying client records are present.

---

### Edge Cases

- What happens when one of the target files already contains dense narrative content and the mock data
  must be added without breaking readability?
- How does the system handle portfolios whose mock values need to remain plausible while still being
  obviously synthetic?
- What happens if one dossier becomes much more detailed than the others and side-by-side comparison
  quality drops?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The system MUST enrich the following dossier files with mock data:
  `micro_life.md`, `neo_vida.md`, `titan.md`, `legado_dourado.md`, and
  `corporate_shield.md`.
- **FR-002**: Each target file MUST include additional mock content that expands the dossier with
  portfolio-relevant sample information beyond the existing summary text.
- **FR-003**: The added mock data MUST remain consistent with the portfolio theme, scale, and risk
  profile already described in each dossier.
- **FR-004**: The enriched files MUST use a consistent information structure so comparable details can
  be reviewed across all five dossiers.
- **FR-005**: The mock data MUST be clearly synthetic and MUST NOT include real personal data, real
  policy identifiers, or real company-sensitive records.
- **FR-006**: Each dossier MUST remain understandable as a standalone document after enrichment.
- **FR-007**: The enriched content MUST preserve the existing dossier purpose as an acquisition or risk
  review summary.
- **FR-008**: The mock data MUST include enough detail for a reviewer to identify portfolio
  characteristics, concentrations, anomalies, and potential discussion points in every file.

### Key Entities *(include if feature involves data)*

- **Portfolio Dossier**: A markdown document describing one insurance portfolio, including its summary,
  metrics, anomalies, and additional synthetic supporting detail.
- **Mock Portfolio Data**: Synthetic values and narrative content added to a dossier to simulate a more
  complete portfolio view while remaining safe for demos and analysis.
- **Risk Signal**: A documented pattern, concentration, anomaly, or exposure in a dossier that a
  reviewer can use to compare portfolios and discuss acquisition concerns.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All five target dossier files contain added mock data and can be reviewed without
  requiring any external reference material.
- **SC-002**: A reviewer can identify comparable portfolio details in all five files within 2 minutes
  of opening them.
- **SC-003**: 100% of the enriched dossiers contain mock data that is aligned with their stated
  portfolio type and risk context.
- **SC-004**: 0 real personal identifiers or production-only records are present in the enriched
  dossier set.

## Assumptions

- The requested scope is limited to enriching the five named markdown files.
- Existing narrative content in each dossier remains relevant and should be preserved rather than
  replaced.
- The mock data is intended for analysis, demonstration, and comparison, not for regulatory filing or
  production decision-making.
