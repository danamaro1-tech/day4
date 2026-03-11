"""Commentary page - displays persona commentary and controls generation."""

import streamlit as st
from datetime import datetime
import uuid

from ..app_state import get_selected_upload, get_latest_bundle_for_snapshot, register_bundle, get_available_uploads
from ..services.report_generator import generate_magazine_html
from .news_page import fetch_real_news
from ..models.commentary import PersonaKey, PERSONAS, CommentaryRequest, ExecutionMode, RunStatus
from ..services.commentary import generate_commentary_bundle


def generate_report_markdown(upload, bundle) -> str:
    """Generates a comprehensive markdown report combining portfolio info and agent commentary."""
    report = [
        f"# Portfolio Analysis Report: {upload.portfolio_name}",
        f"**Generated at:** {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')} UTC\n",
        "## 1. Portfolio Overview",
        f"- **Number of Companies:** {len(upload.companies)}",
        f"- **Schema Version:** {upload.schema_version}",
        "\n### Companies Included:",
    ]
    
    for company in upload.companies:
        report.append(f"- **{company.company_name}** (Quality: {company.data_quality_status.value})")
    
    report.append("\n## 2. Agent Commentary")
    
    run_map = {run.persona_key: run for run in bundle.runs}
    
    for persona_key, persona in PERSONAS.items():
        report.append(f"\n### {persona.display_name}")
        run = run_map.get(persona_key)
        
        if not run:
            report.append("_No commentary generated for this persona._\n")
        elif run.status == RunStatus.COMPLETED:
            report.append(f"{run.content}\n")
            report.append(f"*(Generated in {run.duration_ms / 1000:.2f}s)*\n")
        elif run.status == RunStatus.FAILED:
            report.append(f"**Error generating commentary:** {run.error_message}\n")
        else:
            report.append(f"_Status: {run.status.value}_\n")
            
    return "\n".join(report)


def render_commentary_page() -> None:
    st.title("Agent Commentary")
    
    upload = get_selected_upload()
    if not upload:
        st.warning("Please select a portfolio from the Dashboard page first.")
        return
    
    st.subheader(f"Commentary for: {upload.portfolio_name}")
    
    st.markdown("""
    Generate commentary from three fixed personas:
    - **Chief Actuary** - Evaluates reserves, mortality assumptions, and actuarial risks
    - **Legal & Compliance Officer** - Identifies regulatory and contractual risks
    - **Fraud Investigator** - Detects anomalies and suspicious patterns
    """)
    
    col1, col2 = st.columns([3, 1])
    with col1:
        exec_mode = st.selectbox(
            "Execution Mode",
            options=["sequential", "parallel"],
            index=0,
            key="execution_mode_select",
        )
    
    snapshot_id = f"snap_{upload.upload_id}"
    
    with col2:
        if st.button("Generate Commentary", type="primary"):
            with st.spinner("Generating commentary from all personas..."):
                req = CommentaryRequest(
                    snapshot_id=snapshot_id,
                    requested_by=st.session_state.get("authenticated_user", "unknown"),
                    execution_mode=ExecutionMode(exec_mode)
                )
                bundle = generate_commentary_bundle(upload, req)
                register_bundle(snapshot_id, bundle)
                st.session_state["_commentary_requested"] = True
                st.toast("Commentary generation triggered!")
    
    st.markdown("---")
    
    bundle = get_latest_bundle_for_snapshot(snapshot_id)
    
    if not bundle:
        st.info("Click 'Generate Commentary' to produce persona commentary.")
        return
    
    # Report Export Button
    uploads = get_available_uploads()
    news = fetch_real_news()
    if not news:
        news = [{"title": "Market Consolidations Continue", "source": "Internal", "date": "Today"}]
        
    report_html = generate_magazine_html(upload, bundle, uploads, news)
    
    col_dl1, col_dl2 = st.columns([4, 1.5])
    with col_dl2:
        st.download_button(
            label="📥 Download Magazine Report",
            data=report_html,
            file_name=f"{upload.portfolio_name}_LEVEL_Magazine.html",
            mime="text/html",
            type="primary",
            use_container_width=True
        )
    st.subheader("Discussion Panel")
    
    # Map runs by persona for easy display
    run_map = {run.persona_key: run for run in bundle.runs}
    
    # Avatars mapping for a corporate, realistic feel
    avatar_map = {
        PersonaKey.CHIEF_ACTUARY: "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&q=80&w=200&h=200",
        PersonaKey.LEGAL_COMPLIANCE_OFFICER: "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&q=80&w=200&h=200",
        PersonaKey.FRAUD_INVESTIGATOR: "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&q=80&w=200&h=200"
    }
    
    for idx, (persona_key, persona) in enumerate(PERSONAS.items()):
        run = run_map.get(persona_key)
        
        if not run:
            continue
            
        with st.chat_message(persona.display_name, avatar=avatar_map[persona_key]):
            st.markdown(f"**{persona.display_name}** | *v{persona.prompt_version}*")
            st.markdown("---")
            
            if run.status == RunStatus.COMPLETED:
                st.markdown(run.content)
                st.caption(f"⏱️ Analysis generated in {run.duration_ms / 1000:.2f}s")
            elif run.status == RunStatus.FAILED:
                st.error(f"Generation failed: {run.error_message}")
            else:
                st.info(f"Status: {run.status.value}")
