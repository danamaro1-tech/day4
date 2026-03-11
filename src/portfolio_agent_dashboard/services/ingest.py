"""Upload normalization, nested dictionary assembly, and lineage capture."""

import os
import uuid
from datetime import datetime
from typing import Any, Dict, List, Optional

from ..models.portfolio import (
    PortfolioUpload,
    CompanyRecord,
    IngestStatus,
    DataQualityStatus,
    ValidationSummary,
)
from .validation import validate_upload, format_validation_summary


def process_upload(
    filename: str,
    content: bytes,
    uploaded_by: str,
) -> PortfolioUpload:
    """Process an uploaded file and return a normalized PortfolioUpload."""
    validation_result = validate_upload(filename, content)
    validation_summary = ValidationSummary(**format_validation_summary(validation_result))
    
    if not validation_result.is_valid:
        return PortfolioUpload(
            upload_id=str(uuid.uuid4()),
            source_name=filename,
            uploaded_by=uploaded_by,
            uploaded_at=datetime.utcnow(),
            portfolio_name=_extract_portfolio_name(filename),
            companies=[],
            validation_summary=validation_summary,
            ingest_status=IngestStatus.REJECTED,
        )
    
    text = content.decode("utf-8")
    companies = _extract_companies(text, filename)
    
    return PortfolioUpload(
        upload_id=str(uuid.uuid4()),
        source_name=filename,
        uploaded_by=uploaded_by,
        uploaded_at=datetime.utcnow(),
        portfolio_name=_extract_portfolio_name(filename),
        companies=companies,
        validation_summary=validation_summary,
        ingest_status=IngestStatus.AVAILABLE,
    )


def _extract_portfolio_name(filename: str) -> str:
    base = os.path.basename(filename)
    name, _ = os.path.splitext(base)
    return name


def _extract_companies(text: str, filename: str) -> List[CompanyRecord]:
    """Extract company records from upload content."""
    portfolio_name = _extract_portfolio_name(filename)
    companies: List[CompanyRecord] = []
    
    if _looks_like_single_company(text):
        company = _build_single_company(text, portfolio_name)
        companies.append(company)
    else:
        company = _build_single_company(text, portfolio_name)
        companies.append(company)
    
    return companies


def _looks_like_single_company(text: str) -> bool:
    return True


def _build_single_company(text: str, portfolio_name: str) -> CompanyRecord:
    company_id = f"{portfolio_name.lower().replace(' ', '-')}-{uuid.uuid4().hex[:8]}"
    
    attributes = _extract_attributes(text)
    variables = _extract_variables(text)
    
    quality = DataQualityStatus.PARTIAL
    if attributes and variables:
        quality = DataQualityStatus.COMPLETE
    elif not attributes and not variables:
        quality = DataQualityStatus.INSUFFICIENT
    
    return CompanyRecord(
        company_id=company_id,
        company_name=portfolio_name,
        portfolio_name=portfolio_name,
        attributes=attributes,
        variables=variables,
        data_quality_status=quality,
    )


def _extract_attributes(text: str) -> Dict[str, Any]:
    attributes: Dict[str, Any] = {}
    
    import re
    
    metrics_patterns = [
        (r"Nº de Apólices Ativas:\s*([\d.,]+)", "active_policies"),
        (r"Idade Média:\s*([\d.,]+)", "average_age"),
        (r"Capital Seguro Médio:\s*([\d.,]+ €)", "average_insured_capital"),
        (r"Prémios Anuais Brutos:\s*([\d.,]+M? €)", "annual_gross_premiums"),
        (r"Reservas Técnicas.*:\s*([\d.,]+M? €)", "technical_reserves"),
    ]
    
    for pattern, key in metrics_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            attributes[key] = match.group(1).strip()
    
    attributes["content_length"] = len(text)
    attributes["has_anomalies"] = "Anomalia" in text or "Anomaly" in text
    
    return attributes


def _extract_variables(text: str) -> Dict[str, Any]:
    variables: Dict[str, Any] = {}
    
    if "mortalidade" in text.lower() or "mortality" in text.lower():
        variables["mortality_assumptions"] = "detected"
    
    if "lapse" in text.lower() or "resgate" in text.lower():
        variables["lapse_rates"] = "detected"
    
    if "reserva" in text.lower() or "reserve" in text.lower():
        variables["reserve_adequacy"] = "detected"
    
    if "compliance" in text.lower() or "RGPD" in text or "Solvência" in text:
        variables["regulatory_compliance"] = "detected"
    
    if "contrat" in text.lower() or "cláusula" in text.lower():
        variables["contract_clauses"] = "detected"
    
    if "sinistro" in text.lower() or "claim" in text.lower():
        variables["claim_patterns"] = "detected"
    
    if "corretor" in text.lower() or "broker" in text.lower():
        variables["distribution_concentration"] = "detected"
    
    return variables
