"""Upload page - handles portfolio upload and validation."""

from typing import List
import streamlit as st

from ..app_state import register_upload, get_available_uploads
from ..models.portfolio import PortfolioUpload, CompanyRecord, IngestStatus, DataQualityStatus


def render_upload_page() -> None:
    st.title("Upload Portfolio Information")
    
    st.markdown("""
    Upload portfolio information packages for analysis. Each upload can contain one or multiple companies.
    """)
    
    uploaded_file = st.file_uploader(
        "Select portfolio file",
        type=["md", "json"],
        help="Upload a Markdown dossier or JSON portfolio package",
    )
    
    if uploaded_file is not None:
        if st.button("Process Upload", type="primary"):
            with st.spinner("Processing upload..."):
                upload = _process_upload(uploaded_file)
                register_upload(upload)
                st.success(f"Successfully processed: {upload.source_name}")
                st.rerun()
    
    st.markdown("---")
    st.subheader("Available Uploads")
    
    uploads = get_available_uploads()
    if not uploads:
        st.info("No uploads available. Upload a portfolio file to begin.")
    else:
        for upload_id, upload in uploads.items():
            with st.expander(f"{upload.source_name} ({len(upload.companies)} companies)"):
                st.json({
                    "upload_id": upload.upload_id,
                    "uploaded_by": upload.uploaded_by,
                    "uploaded_at": upload.uploaded_at.isoformat(),
                    "companies": [c.company_name for c in upload.companies],
                })


def _process_upload(uploaded_file) -> PortfolioUpload:
    from datetime import datetime
    import uuid
    
    content = uploaded_file.read().decode("utf-8")
    filename = uploaded_file.name
    
    companies = _extract_companies_from_content(content, filename)
    
    return PortfolioUpload(
        upload_id=str(uuid.uuid4()),
        source_name=filename,
        uploaded_by=st.session_state.get("authenticated_user", "unknown"),
        uploaded_at=datetime.utcnow(),
        portfolio_name=filename.replace(".md", "").replace(".json", ""),
        companies=companies,
        ingest_status=IngestStatus.AVAILABLE,
    )


def _extract_companies_from_content(content: str, filename: str) -> List[CompanyRecord]:
    import uuid
    
    portfolio_name = filename.replace(".md", "").replace(".json", "")
    
    if "Portefólio" in content or "Portfolio" in content:
        return [
            CompanyRecord(
                company_id=f"{portfolio_name}-company-1",
                company_name=portfolio_name,
                portfolio_name=portfolio_name,
                attributes={"raw_content_length": len(content)},
                variables={"raw_content": content},
                data_quality_status=DataQualityStatus.PARTIAL,
            )
        ]
    
    return [
        CompanyRecord(
            company_id=f"{portfolio_name}-company-1",
            company_name=portfolio_name,
            portfolio_name=portfolio_name,
            attributes={"raw_content_length": len(content)},
            variables={"raw_content": content},
            data_quality_status=DataQualityStatus.PARTIAL,
        )
    ]
