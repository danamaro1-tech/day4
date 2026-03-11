"""Shared session and selector state management."""

from typing import Any, Dict, List, Optional
import streamlit as st

from .models.portfolio import PortfolioUpload, IngestStatus, VARIABLE_CATALOG
from .models.commentary import CommentaryBundle, PersonaKey


def initialize_session_state() -> None:
    """Initialize all required session state variables."""
    if "uploads" not in st.session_state:
        st.session_state.uploads: Dict[str, PortfolioUpload] = {}
    
    if "selected_upload_id" not in st.session_state:
        st.session_state.selected_upload_id: Optional[str] = None
    
    if "selected_company_ids" not in st.session_state:
        st.session_state.selected_company_ids: List[str] = []
    
    if "selected_variable_keys" not in st.session_state:
        st.session_state.selected_variable_keys: List[str] = [
            v.variable_key for v in VARIABLE_CATALOG if v.is_active
        ]
    
    if "current_snapshot_id" not in st.session_state:
        st.session_state.current_snapshot_id: Optional[str] = None
    
    if "commentary_bundles" not in st.session_state:
        st.session_state.commentary_bundles: Dict[str, CommentaryBundle] = {}
    
    if "execution_mode" not in st.session_state:
        st.session_state.execution_mode = "sequential"


def get_available_uploads() -> Dict[str, PortfolioUpload]:
    """Return all uploads that are available for analysis."""
    return {
        uid: upload
        for uid, upload in st.session_state.uploads.items()
        if upload.ingest_status == IngestStatus.AVAILABLE
    }


def get_selected_upload() -> Optional[PortfolioUpload]:
    """Return the currently selected upload or None."""
    upload_id = st.session_state.selected_upload_id
    if upload_id:
        return st.session_state.uploads.get(upload_id)
    return None


def get_selected_companies() -> List[str]:
    """Return the list of selected company IDs."""
    return st.session_state.selected_company_ids


def get_selected_variables() -> List[str]:
    """Return the list of selected variable keys."""
    return st.session_state.selected_variable_keys


def set_selected_upload(upload_id: Optional[str]) -> None:
    """Set the selected upload and reset dependent selections."""
    st.session_state.selected_upload_id = upload_id
    st.session_state.selected_company_ids = []
    st.session_state.current_snapshot_id = None


def set_selected_companies(company_ids: List[str]) -> None:
    """Set the selected companies and invalidate snapshot."""
    st.session_state.selected_company_ids = company_ids
    st.session_state.current_snapshot_id = None


def set_selected_variables(variable_keys: List[str]) -> None:
    """Set the selected variables and invalidate commentary."""
    st.session_state.selected_variable_keys = variable_keys


def register_upload(upload: PortfolioUpload) -> None:
    """Register a new upload in session state."""
    st.session_state.uploads[upload.upload_id] = upload


def get_latest_bundle_for_snapshot(snapshot_id: str) -> Optional[CommentaryBundle]:
    """Return the most recent commentary bundle for a snapshot."""
    return st.session_state.commentary_bundles.get(snapshot_id)


def register_bundle(snapshot_id: str, bundle: CommentaryBundle) -> None:
    """Register a commentary bundle for a snapshot."""
    st.session_state.commentary_bundles[snapshot_id] = bundle
