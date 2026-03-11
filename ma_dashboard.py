"""Portfolio Agent Dashboard - Streamlit entrypoint."""

import streamlit as st

from portfolio_agent_dashboard.config import get_settings
from portfolio_agent_dashboard.auth import ensure_authenticated, get_current_user
from portfolio_agent_dashboard.app_state import initialize_session_state

st.set_page_config(
    page_title="Portfolio Agent Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)


def render_navigation() -> str:
    st.sidebar.title("Portfolio Agent Dashboard")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "Navigate",
        options=["Upload", "Dashboard", "Commentary"],
        label_visibility="collapsed",
    )
    
    st.sidebar.markdown("---")
    
    user = get_current_user()
    if user:
        st.sidebar.markdown(f"**User:** {user}")
    
    return page


def main():
    """Main application entrypoint."""
    settings = get_settings()
    
    if not settings.skip_auth:
        ensure_authenticated()
    
    initialize_session_state()
    
    page = render_navigation()
    
    if page == "Upload":
        from portfolio_agent_dashboard.ui.upload_page import render_upload_page
        render_upload_page()
    elif page == "Dashboard":
        from portfolio_agent_dashboard.ui.dashboard_page import render_dashboard_page
        render_dashboard_page()
    else:
        from portfolio_agent_dashboard.ui.commentary_page import render_commentary_page
        render_commentary_page()


if __name__ == "__main__":
    main()
