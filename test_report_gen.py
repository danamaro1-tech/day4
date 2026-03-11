from portfolio_agent_dashboard.models.portfolio import PortfolioUpload, CompanyRecord
from portfolio_agent_dashboard.services.report_generator import generate_magazine_html
from datetime import datetime


class DummyBundle:
    runs = []


class DummyCompany:
    company_name = "Test Company"
    portfolio_name = "Test Portfolio"
    variables = {"raw_content": "Apólices Ativas: ** 100"}


class DummyUpload:
    companies = [DummyCompany()]


upload = DummyUpload()
bundle = DummyBundle()
uploads = {"test_id": upload}
news_items = [{"title": "Test News", "source": "News Source", "date": "2026-03-11"}]

html = generate_magazine_html(upload, bundle, uploads, news_items)

with open("test_report.html", "w", encoding="utf-8") as f:
    f.write(html)
print("Generated test_report.html successfully!")
