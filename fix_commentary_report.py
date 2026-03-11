import re

with open('src/portfolio_agent_dashboard/ui/commentary_page.py', 'r', encoding='utf-8') as f:
    content = f.read()

# First we need to import our new report generator and news fetcher
imports_addition = '''from ..app_state import get_selected_upload, get_latest_bundle_for_snapshot, register_bundle, get_available_uploads
from ..services.report_generator import generate_magazine_html
from .news_page import fetch_real_news'''

content = re.sub(r'from \.\.app_state import get_selected_upload, get_latest_bundle_for_snapshot, register_bundle', imports_addition, content)


# Now replace the generate_report_markdown function and the button logic
old_func_pattern = r'def generate_report_markdown.*?return \"\n\"\.join\(report\)'
content = re.sub(old_func_pattern, '', content, flags=re.DOTALL)

# Find the download button section and replace it
button_pattern = r'# Report Export Button.*?(?=st\.subheader\("Discussion Panel"\))'

new_button_logic = '''# Report Export Button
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
    '''
    
content = re.sub(button_pattern, new_button_logic, content, flags=re.DOTALL)

with open('src/portfolio_agent_dashboard/ui/commentary_page.py', 'w', encoding='utf-8') as f:
    f.write(content)
