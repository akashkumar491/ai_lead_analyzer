# AI Lead Qualification Tool

Streamlit app that qualifies inbound sales leads using AI-powered company research and structured evaluation.

## Quick Start (Local)

1. Clone and create virtual environment:

```bash
git clone <repo-url>
cd ai-lead-qualification
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

2. Configure environment:

```bash
cp .env.example .env
# Edit .env with your API keys
```

3. Run:

```bash
streamlit run app.py
```

Opens at `http://localhost:8501`.

## Deployment (Streamlit Cloud)

1. Push repo to GitHub
2. Go to [Streamlit Cloud](https://streamlit.io/cloud) → "New app"
3. Select your repo, branch, and `app.py` as main file
4. Click "Advanced settings" → "Secrets" tab
5. Paste your secrets (see below)
6. Click "Deploy"

Your app is live at `https://<your-app>.streamlit.app`.

## Secrets

**Local development:** Use `.env` file (created from `.env.example`)

**Streamlit Cloud:** Use secrets in the UI (TOML format)

Required secrets:

| Secret | Source | Notes |
|--------|--------|-------|
| `GOOGLE_API_KEY` | [Google AI Studio](https://aistudio.google.com/apikey) | Required |
| `TAVILY_API_KEY` | [Tavily](https://tavily.com) | Required |
| `GEMINI_MODEL` | — | Optional, defaults to `gemini-2.5-flash` |
| `DATABASE_URL` | [Neon](https://neon.tech) | PostgreSQL connection string for cloud |

**Example secrets (Streamlit Cloud UI):**

```toml
GOOGLE_API_KEY = "your-key-here"
TAVILY_API_KEY = "tvly-your-key-here"
GEMINI_MODEL = "gemini-2.5-flash"
DATABASE_URL = "postgresql://user:pass@host/dbname?sslmode=require"
```

## Usage

1. Enter lead details (company, website, service, budget, goal)
2. Click **"Qualify Lead"** to analyze
3. View HIGH/MEDIUM/LOW classification with reasoning and next steps
4. Recent qualifications appear below the form

## Architecture

- **Tavily** — company research (products, services, industry)
- **LangChain + Gemini** — structured qualification via Pydantic output
- **PostgreSQL (Neon)** — persistent data in production
- **SQLite** — local development fallback
- **Streamlit** — single-page UI

## Tech Stack

- Python 3.12+
- Streamlit
- LangChain + LangChain Google GenAI
- Tavily Python SDK
- SQLAlchemy + psycopg2-binary
- Pydantic
- python-dotenv

## Project Structure

```
├── app.py                     # Streamlit UI
├── config/
│   └── settings.py            # Environment config (reads secrets)
├── models/
│   └── schemas.py             # Pydantic models
├── services/
│   ├── research_service.py    # Tavily company research
│   ├── qualification_service.py # Gemini LLM qualification
│   └── lead_service.py        # Orchestration
├── database/
│   ├── database.py            # SQLAlchemy setup
│   └── repository.py          # CRUD operations
├── prompts/
│   └── qualification_prompt.py # LLM prompts
├── utils/
│   └── validators.py          # Input validation
├── .streamlit/
│   ├── secrets.toml           # Secrets (gitignored)
│   └── secrets.toml.example   # Template
├── .env.example               # Local env template
├── requirements.txt
└── README.md
```
