import re

with open('src/portfolio_agent_dashboard/ui/news_page.py', 'r', encoding='utf-8') as f:
    content = f.read()

new_content = '''"""News page displaying recent market acquisitions."""

import streamlit as st
import requests
import xml.etree.ElementTree as ET
from datetime import datetime

@st.cache_data(ttl=3600)  # Cache the news for 1 hour to avoid spamming the API
def fetch_real_news():
    try:
        url = 'https://news.google.com/rss/search?q=insurance+mergers+acquisitions&hl=en-US&gl=US&ceid=US:en'
        response = requests.get(url, timeout=10)
        root = ET.fromstring(response.content)
        
        news_items = []
        for item in root.findall('./channel/item')[:5]:  # Get top 5 news
            title_full = item.find('title').text
            # Usually the source is after the last hyphen
            parts = title_full.rsplit(' - ', 1)
            title = parts[0] if len(parts) > 1 else title_full
            source = parts[1] if len(parts) > 1 else "Industry News"
            
            link = item.find('link').text
            pub_date = item.find('pubDate').text
            
            # Format date beautifully
            try:
                # E.g., Wed, 11 Mar 2026 06:45:15 GMT
                dt = datetime.strptime(pub_date, "%a, %d %b %Y %H:%M:%S %Z")
                date_str = dt.strftime("%d %b %Y")
            except:
                date_str = pub_date
                
            news_items.append({
                "title": title,
                "source": source,
                "link": link,
                "date": date_str
            })
        return news_items
    except Exception as e:
        return []

def render_news_page() -> None:
    st.title("Market Intel")
    st.markdown("### Real-Time Mergers & Acquisitions")
    st.markdown("Stay ahead of the curve. Live feed of market consolidations and strategic acquisitions.", unsafe_allow_html=True)
    
    st.markdown("---")
    
    with st.spinner("Fetching latest market intel..."):
        news = fetch_real_news()
        
    if not news:
        st.error("Could not fetch live news at this moment. Please check your connection.")
        return
        
    # Rotate some premium corporate images for the news
    images = [
        "https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&q=80&w=200&h=200",
        "https://images.unsplash.com/photo-1554469384-e58fac16e23a?auto=format&fit=crop&q=80&w=200&h=200",
        "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?auto=format&fit=crop&q=80&w=200&h=200",
        "https://images.unsplash.com/photo-1507679799987-c73779587ccf?auto=format&fit=crop&q=80&w=200&h=200",
        "https://images.unsplash.com/photo-1497366216548-37526070297c?auto=format&fit=crop&q=80&w=200&h=200"
    ]
    
    for idx, item in enumerate(news):
        with st.container():
            col1, col2 = st.columns([1, 4])
            with col1:
                img_url = images[idx % len(images)]
                st.image(img_url, use_column_width=True, caption=item["date"])
            with col2:
                st.markdown(f"<h3 style='margin-bottom:0; padding-bottom:0; color:#00FFA3;'>{item['title']}</h3>", unsafe_allow_html=True)
                st.markdown(f"**Source:** {item['source']}")
                st.markdown(f"Latest intelligence from the global insurance and financial sectors. This M&A move could impact market pricing, capacity, and regional dominance.")
                st.markdown(f"[Read Full Briefing →]({item['link']})")
        
        st.markdown("---")

    # Newsletter signup
    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.expander("📩 Get M&A Alerts directly in your inbox"):
        st.markdown("Never miss a strategic market move.")
        col_input, col_btn = st.columns([3, 1])
        with col_input:
            st.text_input("Corporate Email", label_visibility="collapsed", placeholder="executive@company.com")
        with col_btn:
            st.button("Subscribe", use_container_width=True)
'''

with open('src/portfolio_agent_dashboard/ui/news_page.py', 'w', encoding='utf-8') as f:
    f.write(new_content)
