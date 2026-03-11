"""Landing page for Level AI Portfolio Dashboard."""

import streamlit as st

def render_landing_page() -> None:
    # Hero Section
    st.markdown("""
    <div style="text-align: center; padding: 4rem 1rem;">
        <h1 style="font-size: 4rem; margin-bottom: 1rem; line-height: 1.2;">
            Unlock the Power of <br><span style="color: #00FFA3; text-shadow: 0 0 20px rgba(0,255,163,0.5);">Level AI</span> Portfolio Intelligence
        </h1>
        <p style="font-size: 1.4rem; color: #E2E8F0; max-width: 800px; margin: 0 auto 2rem auto; line-height: 1.6;">
            Stop analyzing complex portfolios manually. Upload your data and let our elite board of AI Specialists—a <b>Chief Actuary</b>, <b>Compliance Officer</b>, and <b>Fraud Investigator</b>—dissect your risks and uncover hidden opportunities in seconds.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # How it works section
    st.markdown("<h2 style='text-align: center; margin-bottom: 2rem;'>How It Works</h2>", unsafe_allow_html=True)
    col_w1, col_w2, col_w3 = st.columns(3)
    
    with col_w1:
        st.markdown("<h3 style='text-align: center; color: #00FFA3;'>1. Upload</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center;'>Drop your portfolio files (JSON or Markdown) securely into our encrypted system.</p>", unsafe_allow_html=True)
        
    with col_w2:
        st.markdown("<h3 style='text-align: center; color: #00FFA3;'>2. Analyze</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center;'>Our AI Board scans every clause, number, and pattern concurrently.</p>", unsafe_allow_html=True)
        
    with col_w3:
        st.markdown("<h3 style='text-align: center; color: #00FFA3;'>3. Dominate</h3>", unsafe_allow_html=True)
        st.markdown("<p style='text-align: center;'>Export comprehensive reports and make data-driven decisions with total confidence.</p>", unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)

    # Pricing Section
    st.markdown("<h2 style='text-align: center; margin-bottom: 2rem;'>Choose Your Level</h2>", unsafe_allow_html=True)
    
    col_p1, col_p2, col_p3 = st.columns(3)
    
    with col_p1:
        st.markdown("""
        <div style="background: rgba(21, 24, 33, 0.6); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 15px; padding: 1.5rem; height: 100%; display: flex; flex-direction: column; align-items: center; text-align: center; backdrop-filter: blur(10px);">
            <h3 style="color: #FFFFFF; font-size: 1.5rem; margin: 0;">Explorer</h3>
            <h2 style="color: #00FFA3; font-size: 2.5rem; margin: 1rem 0;">FREE</h2>
            <ul style="list-style: none; padding: 0; margin-bottom: 2rem; color: #E2E8F0; text-align: left; width: 100%; font-size: 0.9rem;">
                <li style="margin-bottom: 10px;">✔️ <b>3 Portfolio Requests</b></li>
                <li style="margin-bottom: 10px;">✔️ Access to all 3 AI Agents</li>
                <li style="margin-bottom: 10px;">✔️ Standard Speed</li>
                <li style="margin-bottom: 10px; color: #888;">❌ No Report Exports</li>
            </ul>
            <p style="color: #aaa; font-size: 0.8rem; margin-top: auto; padding-bottom: 1rem;">Test the waters.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("Start Free Trial", key="btn_free", use_container_width=True)

    with col_p2:
        st.markdown("""
        <div style="background: linear-gradient(180deg, rgba(0, 255, 163, 0.1) 0%, rgba(10, 11, 16, 0.8) 100%); border: 2px solid #00FFA3; border-radius: 15px; padding: 1.5rem; height: 100%; display: flex; flex-direction: column; align-items: center; text-align: center; backdrop-filter: blur(10px); position: relative; box-shadow: 0 0 30px rgba(0, 255, 163, 0.15);">
            <div style="position: absolute; top: -12px; background: #00FFA3; color: black; padding: 4px 15px; border-radius: 20px; font-weight: bold; font-size: 0.8rem; text-transform: uppercase;">Most Popular</div>
            <h3 style="color: #FFFFFF; font-size: 1.5rem; margin: 0;">Level Premium</h3>
            <h2 style="color: #00FFA3; font-size: 2.5rem; margin: 1rem 0;">€29.99<span style="font-size: 1rem; color: #888;">/mo</span></h2>
            <ul style="list-style: none; padding: 0; margin-bottom: 2rem; color: #E2E8F0; text-align: left; width: 100%; font-size: 0.9rem;">
                <li style="margin-bottom: 10px;">🔥 <b>Unlimited Requests</b></li>
                <li style="margin-bottom: 10px;">⚡ Priority Processing (2x)</li>
                <li style="margin-bottom: 10px;">📥 Full Markdown Exports</li>
                <li style="margin-bottom: 10px;">🧠 Deep-Dive Analytics</li>
            </ul>
            <p style="color: #00FFA3; font-size: 0.8rem; font-weight: bold; margin-top: auto; padding-bottom: 1rem;">Stop guessing, start knowing.</p>
        </div>
        """, unsafe_allow_html=True)
        st.button("⚡ Upgrade Premium", key="btn_premium", type="primary", use_container_width=True)

    with col_p3:
        st.markdown("""
        <div style="background: linear-gradient(180deg, rgba(255, 215, 0, 0.1) 0%, rgba(10, 11, 16, 0.8) 100%); border: 2px solid #FFD700; border-radius: 15px; padding: 1.5rem; height: 100%; display: flex; flex-direction: column; align-items: center; text-align: center; backdrop-filter: blur(10px); position: relative; box-shadow: 0 0 30px rgba(255, 215, 0, 0.15);">
            <div style="position: absolute; top: -12px; background: #FFD700; color: black; padding: 4px 15px; border-radius: 20px; font-weight: bold; font-size: 0.8rem; text-transform: uppercase;">Ultimate Lifestyle</div>
            <h3 style="color: #FFFFFF; font-size: 1.5rem; margin: 0;">Level Infinite</h3>
            <h2 style="color: #FFD700; font-size: 2.5rem; margin: 1rem 0;">€59.99<span style="font-size: 1rem; color: #888;">/mo</span></h2>
            <ul style="list-style: none; padding: 0; margin-bottom: 2rem; color: #E2E8F0; text-align: left; width: 100%; font-size: 0.9rem;">
                <li style="margin-bottom: 10px;">💎 <b>Everything in Premium</b></li>
                <li style="margin-bottom: 10px;">🚀 Instant Processing (3x)</li>
                <li style="margin-bottom: 10px;">📱 <b>+ 1 Year LEVEL Fitness App</b></li>
                <li style="margin-bottom: 10px;">💪 Elevate your wealth AND health</li>
            </ul>
            <p style="color: #FFD700; font-size: 0.8rem; font-weight: bold; margin-top: auto; padding-bottom: 1rem;">Invest in your portfolio, invest in yourself.</p>
        </div>
        """, unsafe_allow_html=True)
        # Custom button styling for the infinite plan using inline HTML to bypass Streamlit's limited button colors
        st.markdown("""
        <style>
        .infinite-btn {
            display: block; width: 100%; padding: 0.5rem 1rem; text-align: center;
            background: linear-gradient(90deg, #b8860b 0%, #FFD700 100%); color: #000;
            font-weight: 800; border-radius: 8px; text-decoration: none; text-transform: uppercase;
            letter-spacing: 1px; font-size: 0.85rem; box-shadow: 0 4px 15px rgba(255, 215, 0, 0.4);
            transition: all 0.3s ease;
        }
        .infinite-btn:hover {
            transform: translateY(-2px); box-shadow: 0 6px 20px rgba(255, 215, 0, 0.6);
            color: #000; background: linear-gradient(90deg, #FFD700 0%, #ffe44d 100%);
        }
        </style>
        <a href="#" class="infinite-btn">🏆 Get Level Infinite</a>
        """, unsafe_allow_html=True)
