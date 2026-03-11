"""Portfolio and company models for the dashboard."""

from datetime import datetime
from enum import Enum
from typing import Any, Dict, List, Optional
from pydantic import BaseModel, Field


class IngestStatus(str, Enum):
    UPLOADED = "uploaded"
    VALIDATED = "validated"
    REJECTED = "rejected"
    AVAILABLE = "available"


class DataQualityStatus(str, Enum):
    COMPLETE = "complete"
    PARTIAL = "partial"
    INSUFFICIENT = "insufficient"


class ValidationSummary(BaseModel):
    status: str
    warnings: List[str] = Field(default_factory=list)
    errors: List[str] = Field(default_factory=list)


class CompanyRecord(BaseModel):
    company_id: str
    company_name: str
    portfolio_name: str
    attributes: Dict[str, Any] = Field(default_factory=dict)
    variables: Dict[str, Any] = Field(default_factory=dict)
    data_quality_status: DataQualityStatus = DataQualityStatus.PARTIAL


class PortfolioUpload(BaseModel):
    upload_id: str
    source_name: str
    uploaded_by: str
    uploaded_at: datetime
    portfolio_name: str
    schema_version: str = "1.0.0"
    companies: List[CompanyRecord] = Field(default_factory=list)
    validation_summary: Optional[ValidationSummary] = None
    ingest_status: IngestStatus = IngestStatus.UPLOADED
    raw_artifact_path: Optional[str] = None


class CommentaryVariable(BaseModel):
    variable_key: str
    label: str
    description: str
    category: str
    required_metrics: List[str] = Field(default_factory=list)
    is_active: bool = True


class DashboardSnapshot(BaseModel):
    snapshot_id: str
    upload_id: str
    selected_company_ids: List[str] = Field(default_factory=list)
    selected_variable_keys: List[str] = Field(default_factory=list)
    generated_at: datetime
    metric_payload: Dict[str, Any] = Field(default_factory=dict)
    snapshot_status: str = "partial"


VARIABLE_CATALOG: List[CommentaryVariable] = [
    CommentaryVariable(
        variable_key="mortality_assumptions",
        label="Mortality Assumptions",
        description="Mortality and longevity assumptions used in the portfolio",
        category="actuarial",
        required_metrics=["mortality_table", "improvement_rate"],
    ),
    CommentaryVariable(
        variable_key="lapse_rates",
        label="Lapse Rates",
        description="Policy lapse and surrender rate assumptions",
        category="actuarial",
        required_metrics=["lapse_rate", "surrender_charge"],
    ),
    CommentaryVariable(
        variable_key="reserve_adequacy",
        label="Reserve Adequacy",
        description="Technical reserve adequacy and coverage ratios",
        category="actuarial",
        required_metrics=["reserves", "coverage_ratio"],
    ),
    CommentaryVariable(
        variable_key="regulatory_compliance",
        label="Regulatory Compliance",
        description="Compliance with regulatory frameworks (Solvency II, RGPD)",
        category="compliance",
        required_metrics=["compliance_status", "regulatory_framework"],
    ),
    CommentaryVariable(
        variable_key="contract_clauses",
        label="Contract Clauses",
        description="Key contractual clauses and potential legal risks",
        category="compliance",
        required_metrics=["contract_terms", "exclusions"],
    ),
    CommentaryVariable(
        variable_key="claim_patterns",
        label="Claim Patterns",
        description="Historical claim patterns and anomaly indicators",
        category="fraud",
        required_metrics=["claim_frequency", "claim_severity"],
    ),
    CommentaryVariable(
        variable_key="distribution_concentration",
        label="Distribution Concentration",
        description="Broker and distribution channel concentration risks",
        category="fraud",
        required_metrics=["broker_concentration", "channel_mix"],
    ),
]
