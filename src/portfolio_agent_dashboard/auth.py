"""Internal authentication helpers for the Portfolio Agent Dashboard."""

from typing import Optional
import streamlit as st

from .config import get_settings


def ensure_authenticated() -> None:
    """Ensure the current user is authenticated; show login prompt if not."""
    settings = get_settings()
    
    if settings.skip_auth:
        st.session_state["authenticated_user"] = "local-dev-user"
        return
    
    if "authenticated_user" not in st.session_state:
        st.session_state["authenticated_user"] = None
    
    if st.session_state["authenticated_user"] is None:
        render_login_prompt()
        st.stop()


def render_login_prompt() -> None:
    """Render a simple login form for internal users."""
    st.title("Portfolio Agent Dashboard")
    st.markdown("### Sign In")
    
    with st.form("login_form"):
        username = st.text_input("Username", key="login_username")
        submitted = st.form_submit_button("Sign In")
        
        if submitted and username:
            st.session_state["authenticated_user"] = username
            st.rerun()


def get_current_user() -> Optional[str]:
    """Return the current authenticated username or None."""
    return st.session_state.get("authenticated_user")


def logout() -> None:
    """Clear the current authentication state."""
    if "authenticated_user" in st.session_state:
        del st.session_state["authenticated_user"]
