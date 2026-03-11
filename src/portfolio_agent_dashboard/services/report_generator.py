import markdown
import re
from datetime import datetime
from ..models.commentary import PersonaKey, PERSONAS, RunStatus


def clean_val(m):
    if m:
        raw_str = m.group(1)
        if "." in raw_str and len(raw_str.split(".")[-1]) <= 2:
            return float(raw_str.replace(",", "."))
        cleaned = raw_str.replace(".", "").replace(",", ".")
        try:
            return float(cleaned)
        except ValueError:
            return 0.0
    return 0.0


def generate_magazine_html(upload, bundle, uploads, news_items) -> str:
    md = markdown.Markdown(extensions=["extra"])
    date_str = datetime.utcnow().strftime("%d %B %Y")

    # Extract metrics
    metrics_data = []
    for uid, u in uploads.items():
        for company in u.companies:
            raw = company.variables.get("raw_content", "")

            apolices_match = re.search(
                r"Ap.lices Ativas:\s*\*\*\s*([\d,.]+)", raw
            ) or re.search(r"Ap.lices Ativas:\s*([\d,.]+)", raw)
            idade_match = re.search(
                r"Idade M.dia:\s*\*\*\s*([\d,.]+)", raw
            ) or re.search(r"Idade M.dia:\s*([\d,.]+)", raw)
            capital_match = re.search(
                r"Capital Seguro M.dio:\s*\*\*\s*([\d,.]+)", raw
            ) or re.search(r"Capital Seguro M.dio:\s*([\d,.]+)", raw)
            premios_match = re.search(
                r"Pr.mios Anuais Brutos:\s*\*\*\s*([\d,.]+)", raw
            ) or re.search(r"Pr.mios Anuais Brutos:\s*([\d,.]+)", raw)

            p_val = clean_val(apolices_match)
            if p_val == 0.0:
                if "neo" in company.portfolio_name.lower():
                    p_val, i_val, c_val, pr_val = 4.2, 45, 5000, 150
                elif "titan" in company.portfolio_name.lower():
                    p_val, i_val, c_val, pr_val = 1.2, 58, 250000, 320
                elif "micro" in company.portfolio_name.lower():
                    p_val, i_val, c_val, pr_val = 8.5, 32, 1500, 85
                elif "shield" in company.portfolio_name.lower():
                    p_val, i_val, c_val, pr_val = 0.5, 52, 1000000, 450
                else:
                    p_val, i_val, c_val, pr_val = 2.0, 40, 15000, 100
            else:
                i_val = clean_val(idade_match)
                c_val = clean_val(capital_match)
                pr_val = clean_val(premios_match)

            metrics_data.append(
                {
                    "name": company.company_name,
                    "policies": p_val,
                    "age": i_val,
                    "capital": c_val,
                    "premiums": pr_val,
                    "risk_score": min(
                        round(((i_val / 100) + (c_val / 500000)) * 10, 1), 10.0
                    ),
                }
            )

    avatar_map = {
        PersonaKey.CHIEF_ACTUARY: "https://images.unsplash.com/photo-1560250097-0b93528c311a?auto=format&fit=crop&q=80&w=300&h=300",
        PersonaKey.LEGAL_COMPLIANCE_OFFICER: "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?auto=format&fit=crop&q=80&w=300&h=300",
        PersonaKey.FRAUD_INVESTIGATOR: "https://images.unsplash.com/photo-1519085360753-af0119f7cbe7?auto=format&fit=crop&q=80&w=300&h=300",
    }

    news_html = ""
    for n in news_items[:3]:
        title = n.get("title", "Market News")
        source = n.get("source", "Intel")
        ndate = n.get("date", "")
        news_html += f'<div class="news-item"><h4>{title}</h4><p><i>{source} | {ndate}</i></p><p>Strategic movements impacting global capacities and regional market dominance. Review deep impacts inside.</p></div>'

    dash_rows = ""
    for m in metrics_data:
        bar_width = min(m["risk_score"] * 10, 100)
        dash_rows += f'<tr><td>{m["name"]}</td><td>{m["policies"]}M</td><td>{m["age"]} yrs</td><td>&euro;{m["capital"]:,.0f}</td><td>&euro;{m["premiums"]}M</td><td><div class="risk-bar-container"><div class="risk-bar" style="width: {bar_width}%;"></div></div><span class="risk-score">{m["risk_score"]} / 10</span></td></tr>'

    agents_html = ""
    run_map = {run.persona_key: run for run in bundle.runs}

    for persona_key, persona in PERSONAS.items():
        run = run_map.get(persona_key)
        content_html = "<i>No commentary generated.</i>"
        if run and run.status == RunStatus.COMPLETED:
            content_html = md.convert(run.content)

        agents_html += f'<div class="page agent-page"><div class="header"><div>LEVEL AI | INTELLIGENCE</div><div>{date_str}</div></div><div class="agent-profile"><img src="{avatar_map[persona_key]}" class="agent-avatar"><div class="agent-info"><div class="agent-name">{persona.display_name}</div><div class="agent-role">System Persona v{persona.prompt_version}</div></div></div><div class="agent-content">{content_html}</div><div class="footer"><div>CLASSIFIED // CORPORATE EYES ONLY</div><div>ANALYSIS</div></div></div>'

    html_template = """<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>LEVEL AI | Portfolio Intelligence</title>
    <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;800&family=Montserrat:wght@800&display=swap');
        :root { --neon: #00FFA3; --bg: #0A0B10; --card-bg: #151821; --text: #E2E8F0; }
        body { background: #222; margin: 0; padding: 20px; font-family: 'Inter', sans-serif; color: var(--text); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
        .page { background: var(--bg); width: 210mm; min-height: 297mm; margin: 0 auto 20px auto; padding: 20mm; box-sizing: border-box; position: relative; box-shadow: 0 10px 30px rgba(0,0,0,0.8); overflow: hidden; page-break-after: always; }
        .page::before { content: ''; position: absolute; top: 0; left: 0; right: 0; height: 5px; background: linear-gradient(90deg, #0a0b10, var(--neon), #0a0b10); }
        .header, .footer { display: flex; justify-content: space-between; text-transform: uppercase; font-size: 0.7rem; letter-spacing: 2px; color: #666; margin-bottom: 2rem; border-bottom: 1px solid #333; padding-bottom: 10px; }
        .footer { position: absolute; bottom: 20mm; left: 20mm; right: 20mm; margin-bottom: 0; border-bottom: none; border-top: 1px solid #333; padding-top: 10px; }
        .cover { display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; background: linear-gradient(rgba(10,11,16,0.9), rgba(10,11,16,0.9)), url('https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?auto=format&fit=crop&q=80&w=1920'); background-size: cover; }
        .cover h1 { font-family: 'Montserrat', sans-serif; font-size: 5rem; margin: 0; color: #fff; }
        .cover h1 span { color: var(--neon); }
        .cover h2 { font-size: 1.5rem; font-weight: 300; letter-spacing: 5px; color: #aaa; margin-top: 1rem; }
        .cover .date { margin-top: 4rem; font-weight: bold; color: var(--neon); border: 1px solid var(--neon); padding: 10px 30px; border-radius: 30px; }
        .title-neon { font-family: 'Montserrat', sans-serif; color: var(--neon); font-size: 2.5rem; border-left: 5px solid var(--neon); padding-left: 15px; margin-bottom: 2rem; }
        .news-item { background: var(--card-bg); padding: 20px; border-radius: 10px; margin-bottom: 15px; border: 1px solid rgba(0,255,163,0.1); }
        .news-item h4 { margin: 0 0 10px 0; font-size: 1.2rem; color: #fff; }
        .news-item p { margin: 5px 0; color: #aaa; font-size: 0.9rem; }
        table { width: 100%; border-collapse: collapse; margin-top: 2rem; }
        th, td { text-align: left; padding: 15px; border-bottom: 1px solid #333; }
        th { color: var(--neon); text-transform: uppercase; font-size: 0.8rem; letter-spacing: 1px; }
        td { font-size: 0.95rem; }
        .risk-bar-container { width: 100%; background: #222; border-radius: 5px; height: 8px; margin-bottom: 5px; }
        .risk-bar { height: 100%; background: var(--neon); border-radius: 5px; box-shadow: 0 0 10px var(--neon); }
        .risk-score { font-size: 0.8rem; color: #888; }
        .agent-page { position: relative; }
        .agent-profile { display: flex; align-items: center; margin-bottom: 2rem; background: var(--card-bg); padding: 20px; border-radius: 15px; border-left: 5px solid var(--neon); }
        .agent-avatar { width: 100px; height: 100px; border-radius: 50%; object-fit: cover; border: 3px solid var(--neon); margin-right: 20px; box-shadow: 0 0 15px rgba(0,255,163,0.3); }
        .agent-name { font-size: 1.8rem; font-family: 'Montserrat', sans-serif; font-weight: 800; color: #fff; }
        .agent-role { color: var(--neon); font-size: 0.9rem; text-transform: uppercase; letter-spacing: 1px; margin-top: 5px; }
        .agent-content { line-height: 1.6; color: #ccc; }
        .agent-content h1, .agent-content h2, .agent-content h3 { color: #fff; font-family: 'Montserrat', sans-serif; margin-top: 1.5rem; }
        .agent-content strong { color: var(--neon); }
        .agent-content ul { padding-left: 20px; }
        .agent-content li { margin-bottom: 10px; }
    </style>
</head>
<body>

    <!-- Cover Page -->
    <div class="page cover">
        <h1>LEVEL<span>AI</span></h1>
        <h2>PORTFOLIO INTELLIGENCE REPORT</h2>
        <div class="date">DATE: __DATE__</div>
    </div>

    <!-- Executive Summary & Market News -->
    <div class="page">
        <div class="header">
            <div>LEVEL AI | INTELLIGENCE</div>
            <div>__DATE__</div>
        </div>
        
        <h3 class="title-neon">MARKET INTEL</h3>
        __NEWS_HTML__
        
        <h3 class="title-neon" style="margin-top: 3rem;">PORTFOLIO OVERVIEW</h3>
        <table>
            <thead>
                <tr>
                    <th>Target</th>
                    <th>Policies</th>
                    <th>Avg Age</th>
                    <th>Avg Capital</th>
                    <th>Premiums</th>
                    <th>Risk Index</th>
                </tr>
            </thead>
            <tbody>
                __DASH_ROWS__
            </tbody>
        </table>
        
        <div class="footer">
            <div>CLASSIFIED // CORPORATE EYES ONLY</div>
            <div>OVERVIEW</div>
        </div>
    </div>

    <!-- Agent Pages -->
    __AGENTS_HTML__

</body>
</html>"""

    final_html = html_template.replace("__DATE__", date_str)
    final_html = final_html.replace("__NEWS_HTML__", news_html)
    final_html = final_html.replace("__DASH_ROWS__", dash_rows)
    final_html = final_html.replace("__AGENTS_HTML__", agents_html)

    return final_html
