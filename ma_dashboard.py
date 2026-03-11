"""Portfolio Agent Dashboard - Streamlit entrypoint."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "src"))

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


def inject_premium_css():
    st.markdown("""
    <style>
    /* Modern 2026 Premium Look with Corporate Background */
    
    /* App background - Corporate office with heavy dark overlay */
    .stApp {
        background: linear-gradient(rgba(10, 11, 16, 0.88), rgba(10, 11, 16, 0.95)), url('https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&q=80&w=1920') no-repeat center center fixed !important;
        background-size: cover !important;
    }
    
    /* Top glowing accent */
    .stApp::before {
        content: '';
        position: fixed;
        top: 0; left: 0; right: 0; height: 3px;
        background: linear-gradient(90deg, #0a0b10, #00FFA3, #0a0b10);
        z-index: 9999;
        box-shadow: 0 0 15px #00FFA3;
    }

    /* Sidebar glassmorphism styling */
    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(0, 255, 163, 0.1);
        background: rgba(10, 11, 16, 0.85) !important;
        backdrop-filter: blur(15px);
    }

    /* Enhanced Buttons */
    .stButton>button {
        border-radius: 8px !important;
        border: 1px solid rgba(0, 255, 163, 0.3) !important;
        background: linear-gradient(180deg, rgba(21, 24, 33, 0.8) 0%, rgba(10, 11, 16, 0.8) 100%) !important;
        color: #00FFA3 !important;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3) !important;
        text-transform: uppercase;
        letter-spacing: 1px;
        font-size: 0.85rem;
        backdrop-filter: blur(5px);
    }
    .stButton>button:hover {
        border-color: #00FFA3 !important;
        box-shadow: 0 0 15px rgba(0, 255, 163, 0.4) !important;
        transform: translateY(-2px);
        color: #FFFFFF !important;
    }
    
    /* Primary Action Buttons */
    .stButton>button[data-baseweb="button"]:has(div.st-emotion-cache-1n76uvr),
    .stDownloadButton>button {
        background: linear-gradient(90deg, #008f5a 0%, #00FFA3 100%) !important;
        color: #000000 !important;
        font-weight: 800 !important;
        border: none !important;
        box-shadow: 0 0 20px rgba(0, 255, 163, 0.3) !important;
    }
    .stButton>button[data-baseweb="button"]:has(div.st-emotion-cache-1n76uvr):hover,
    .stDownloadButton>button:hover {
        background: linear-gradient(90deg, #00FFA3 0%, #a1ffda 100%) !important;
        box-shadow: 0 0 30px rgba(0, 255, 163, 0.6) !important;
    }

    /* Expander Containers & standard cards */
    [data-testid="stExpander"] {
        background-color: rgba(21, 24, 33, 0.65) !important;
        border: 1px solid rgba(0, 255, 163, 0.15) !important;
        border-radius: 12px !important;
        overflow: hidden;
        backdrop-filter: blur(10px);
    }
    
    /* Chat Messages / Speech Bubbles */
    [data-testid="stChatMessage"] {
        background: linear-gradient(135deg, rgba(21, 24, 33, 0.85) 0%, rgba(10, 11, 16, 0.9) 100%) !important;
        border: 1px solid rgba(0, 255, 163, 0.2) !important;
        border-radius: 0 20px 20px 20px !important;
        padding: 1.5rem !important;
        margin-bottom: 2rem !important;
        backdrop-filter: blur(12px) !important;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5) !important;
        transition: transform 0.3s ease, border-color 0.3s ease;
    }
    [data-testid="stChatMessage"]:hover {
        transform: translateY(-3px);
        border-color: rgba(0, 255, 163, 0.5) !important;
        box-shadow: 0 15px 35px rgba(0, 255, 163, 0.15) !important;
    }
    
    /* Chat Avatar Image Styling */
    [data-testid="stChatMessage"] img {
        border: 2px solid #00FFA3 !important;
        border-radius: 50% !important;
        box-shadow: 0 0 15px rgba(0, 255, 163, 0.5) !important;
        width: 3.5rem !important;
        height: 3.5rem !important;
        object-fit: cover !important;
    }
    
    /* Metrics */
    [data-testid="stMetricValue"] {
        color: #00FFA3;
        text-shadow: 0 0 10px rgba(0, 255, 163, 0.3);
    }
    
    /* Typography Overrides */
    h1 {
        background: linear-gradient(90deg, #FFFFFF, #00FFA3);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800 !important;
        letter-spacing: -1px;
    }
    h2, h3 {
        color: #FFFFFF !important;
        font-weight: 600 !important;
    }
    
    /* Success/Info Messages */
    .stAlert {
        border-radius: 8px !important;
        border: 1px solid rgba(0, 255, 163, 0.2);
        background-color: rgba(21, 24, 33, 0.7) !important;
        backdrop-filter: blur(10px);
    }
    </style>
    """, unsafe_allow_html=True)

def render_navigation() -> str:
    st.sidebar.title("Portfolio Agent Dashboard")
    st.sidebar.markdown("---")
    
    page = st.sidebar.radio(
        "Navigate",
        options=["Home", "Market Intel", "Upload", "Dashboard", "Commentary"],
        label_visibility="collapsed",
    )
    
    st.sidebar.markdown("---")
    
    
    return page

def main():
    """Main application entrypoint."""
    settings = get_settings()
    
    if not settings.skip_auth:
        ensure_authenticated()
    
    initialize_session_state()
    inject_premium_css()
    
    page = render_navigation()
    
    if page == "Home":
        from portfolio_agent_dashboard.ui.landing_page import render_landing_page
        render_landing_page()
    elif page == "Market Intel":
        from portfolio_agent_dashboard.ui.news_page import render_news_page
        render_news_page()
    elif page == "Upload":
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
