# Level AI | Portfolio Agent Dashboard

![Python](https://img.shields.io/badge/python-3.12-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

**Level AI Portfolio Agent Dashboard** is a premium, corporate-grade Streamlit application designed for M&A portfolio analysis. It leverages AI agents (powered by DeepSeek) to ingest portfolio data, perform cross-portfolio comparisons, fetch real-time market intelligence, and generate high-end, downloadable HTML "Magazine" reports.

## 🌟 Key Features

- **🚀 Premium 2026 Corporate UI**: Custom dark-mode interface with Level's signature Neon Green (`#00FFA3`) brand identity, glassmorphism effects, and highly polished aesthetics.
- **📊 Cross-Portfolio Comparative Analytics**: Upload multiple portfolio Markdown/JSON files and visualize side-by-side risk, policy counts, average ages, capital, and premium metrics.
- **📰 Real-Time Market Intel**: Fetches live M&A news dynamically using Google News RSS feeds to keep intelligence current.
- **🤖 Autonomous AI Agents**: Multiple LLM personas (Chief Actuary, Legal/Compliance Officer, Fraud Investigator) analyze uploaded portfolios and provide specialized, strategic commentary.
- **📑 Magazine Report Generator**: Compiles metrics, live news, and agent commentary into a stunning, printable corporate HTML dossier.

## 🛠️ Technology Stack

- **Frontend/Framework**: Streamlit (with heavily customized CSS)
- **Backend/Logic**: Python 3.12, Pandas, Regex
- **AI Integration**: OpenAI Python SDK (routing to DeepSeek APIs)
- **Document Generation**: Markdown, Custom HTML/CSS

## ⚙️ Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone https://github.com/danamaro1-tech/day4.git
   cd day4
   ```

2. **Install dependencies:**
   Ensure you have Python 3.12+ installed, then run:
   ```bash
   pip install streamlit pandas pydantic openai markdown duckdb
   ```

3. **Configure Secrets:**
   Create a `.streamlit/secrets.toml` file in the root directory and add your LLM API keys:
   ```toml
   [deepseek]
   api_key = "your-deepseek-api-key-here"
   ```

4. **Run the Dashboard:**
   ```bash
   streamlit run ma_dashboard.py
   ```

## 📂 Project Structure

```text
├── ma_dashboard.py                    # Main Streamlit Entrypoint
├── README.md                          # Project Documentation
├── .streamlit/
│   └── config.toml                    # Streamlit Theme Configuration
└── src/
    └── portfolio_agent_dashboard/
        ├── app_state.py               # Session State Management
        ├── config.py                  # App Configuration & Settings
        ├── models/                    # Pydantic Data Models (Portfolio, Commentary)
        ├── services/                  # Business Logic (LLM, Report Generation, Ingest)
        └── ui/                        # Streamlit Pages (Upload, Dashboard, News, Commentary)
```

## 🚀 Deployment

**Note on GitHub Pages:** GitHub Pages only supports static sites (HTML/CSS/JS). Because this application requires a live Python server to run Streamlit and communicate with AI APIs, it **cannot** be hosted on GitHub Pages.

**Recommended Free Hosting (Streamlit Community Cloud):**
1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io/).
3. Click "New app" and connect your GitHub account.
4. Select the `day4` repository, the `002-portfolio-agent-dashboard` branch, and set the Main file path to `ma_dashboard.py`.
5. In the "Advanced settings", paste your `secrets.toml` content.
6. Click **Deploy!**
