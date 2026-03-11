import time
from datetime import datetime
import uuid
import openai
from typing import List

from ..config import get_settings
from ..models.portfolio import PortfolioUpload
from ..models.commentary import (
    CommentaryRequest, CommentaryBundle, AgentRun, 
    RunStatus, BundleStatus, PersonaKey, PERSONAS
)

def generate_persona_prompt(persona_key: PersonaKey) -> str:
    prompts = {
        PersonaKey.CHIEF_ACTUARY: "You are the Chief Actuary. Focus your analysis on mortality assumptions, lapse rates, reserve adequacy, and pricing risks.",
        PersonaKey.LEGAL_COMPLIANCE_OFFICER: "You are the Legal & Compliance Officer. Focus your analysis on regulatory compliance, contract clauses, and legal risks.",
        PersonaKey.FRAUD_INVESTIGATOR: "You are the Fraud Investigator. Focus your analysis on claim patterns, anomalies, and potential fraud risks."
    }
    return prompts.get(persona_key, "You are a risk analyst.")

def run_commentary_for_persona(persona_key: PersonaKey, portfolio_content: str, request: CommentaryRequest) -> AgentRun:
    settings = get_settings()
    
    start_time = time.time()
    run = AgentRun(
        run_id=str(uuid.uuid4()),
        snapshot_id=request.snapshot_id,
        persona_key=persona_key,
        execution_mode=request.execution_mode,
        requested_by=request.requested_by,
        requested_at=datetime.utcnow(),
        status=RunStatus.RUNNING
    )
    
    try:
        if not settings.api_key:
            # Mock behavior if no key
            time.sleep(1)
            run.content = f"**Mock {PERSONAS[persona_key].display_name} Analysis:**\n\nBased on the uploaded portfolio, here are my observations from the perspective of a {PERSONAS[persona_key].display_name}. [Configure LLM API key for real output].\n\nContent analyzed: {len(portfolio_content)} characters."
            run.status = RunStatus.COMPLETED
        else:
            client = openai.OpenAI(
                api_key=settings.api_key,
                base_url=settings.base_url
            )
            
            system_prompt = generate_persona_prompt(persona_key)
            user_prompt = f"Analyze the following portfolio data:\n\n{portfolio_content}\n\nProvide a concise analysis."
            
            response = client.chat.completions.create(
                model=settings.model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_tokens=1000,
            )
            
            run.content = response.choices[0].message.content
            run.status = RunStatus.COMPLETED
            
    except Exception as e:
        run.error_message = str(e)
        run.status = RunStatus.FAILED
        
    run.duration_ms = int((time.time() - start_time) * 1000)
    return run

def generate_commentary_bundle(upload: PortfolioUpload, request: CommentaryRequest) -> CommentaryBundle:
    # Combine content from all companies
    content_parts = []
    for company in upload.companies:
        raw = company.variables.get("raw_content", "")
        if raw:
            content_parts.append(f"--- Company: {company.company_name} ---\n{raw}")
            
    portfolio_content = "\n\n".join(content_parts)
    if not portfolio_content:
        portfolio_content = "No raw content available for analysis."
        
    bundle = CommentaryBundle(
        bundle_id=str(uuid.uuid4()),
        snapshot_id=request.snapshot_id,
        generated_at=datetime.utcnow()
    )
    
    # Simple sequential execution for now (can be upgraded to parallel later)
    for persona in request.personas:
        run = run_commentary_for_persona(persona, portfolio_content, request)
        bundle.runs.append(run)
        
    bundle.bundle_status = bundle.compute_status()
    return bundle
