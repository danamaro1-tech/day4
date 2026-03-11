"""Persona, agent run, and commentary bundle models."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class ExecutionMode(str, Enum):
    SEQUENTIAL = "sequential"
    PARALLEL = "parallel"


class RunStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


class BundleStatus(str, Enum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    FAILED = "failed"


class PersonaKey(str, Enum):
    CHIEF_ACTUARY = "chief-actuary"
    LEGAL_COMPLIANCE_OFFICER = "legal-compliance-officer"
    FRAUD_INVESTIGATOR = "fraud-investigator"


class AgentPersona(BaseModel):
    persona_key: PersonaKey
    display_name: str
    prompt_version: str
    source_reference: str
    is_enabled: bool = True


PERSONAS: Dict[PersonaKey, AgentPersona] = {
    PersonaKey.CHIEF_ACTUARY: AgentPersona(
        persona_key=PersonaKey.CHIEF_ACTUARY,
        display_name="Chief Actuary",
        prompt_version="1.0.0",
        source_reference="personas.md#chief-actuary",
        is_enabled=True,
    ),
    PersonaKey.LEGAL_COMPLIANCE_OFFICER: AgentPersona(
        persona_key=PersonaKey.LEGAL_COMPLIANCE_OFFICER,
        display_name="Legal & Compliance Officer",
        prompt_version="1.0.0",
        source_reference="personas.md#legal-compliance-officer",
        is_enabled=True,
    ),
    PersonaKey.FRAUD_INVESTIGATOR: AgentPersona(
        persona_key=PersonaKey.FRAUD_INVESTIGATOR,
        display_name="Fraud Investigator",
        prompt_version="1.0.0",
        source_reference="personas.md#fraud-investigator",
        is_enabled=True,
    ),
}


class CommentaryRequest(BaseModel):
    snapshot_id: str
    requested_by: str
    execution_mode: ExecutionMode = ExecutionMode.SEQUENTIAL
    personas: List[PersonaKey] = Field(
        default_factory=lambda: [
            PersonaKey.CHIEF_ACTUARY,
            PersonaKey.LEGAL_COMPLIANCE_OFFICER,
            PersonaKey.FRAUD_INVESTIGATOR,
        ]
    )


class AgentRun(BaseModel):
    run_id: str
    snapshot_id: str
    persona_key: PersonaKey
    execution_mode: ExecutionMode
    requested_by: str
    requested_at: datetime
    status: RunStatus = RunStatus.QUEUED
    content: Optional[str] = None
    error_message: Optional[str] = None
    request_id: Optional[str] = None
    duration_ms: Optional[int] = None


class CommentaryBundle(BaseModel):
    bundle_id: str
    snapshot_id: str
    runs: List[AgentRun] = Field(default_factory=list)
    bundle_status: BundleStatus = BundleStatus.PARTIAL
    generated_at: Optional[datetime] = None
    missing_personas: List[PersonaKey] = Field(default_factory=list)

    def compute_status(self) -> BundleStatus:
        if not self.runs:
            return BundleStatus.FAILED
        
        completed = sum(1 for r in self.runs if r.status == RunStatus.COMPLETED)
        failed = sum(1 for r in self.runs if r.status == RunStatus.FAILED)
        
        if failed == len(self.runs):
            return BundleStatus.FAILED
        elif completed == len(self.runs):
            return BundleStatus.COMPLETE
        else:
            return BundleStatus.PARTIAL
