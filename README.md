# AI Lead Qualification Tool

Streamlit app that qualifies inbound sales leads using AI-powered company research and structured evaluation.

## Setup

1. Clone and install:

```bash
pip install -r requirements.txt
```

2. Configure environment:

```bash
cp .env.example .env
# Edit .env with your API keys
```

Required keys:
- `GOOGLE_API_KEY` — from [Google AI Studio](https://aistudio.google.com/apikey)
- `TAVILY_API_KEY` — from [Tavily](https://tavily.com)
- `GEMINI_MODEL` — optional, defaults to `gemini-2.5-flash`

3. Run:

```bash
streamlit run app.py
```

## Usage

1. Enter lead details (company, website, service, budget, goal)
2. Click "Qualify Lead"
3. View HIGH/MEDIUM/LOW classification with reasoning and next steps
4. Recent qualifications appear below the form

## Architecture

- **Tavily** — company research (products, services, industry)
- **LangChain + Gemini** — structured qualification via Pydantic output
- **SQLite** — lead persistence via SQLAlchemy
- **Streamlit** — single-page UI

## Project Structure

```
├── app.py                 # Streamlit UI
├── config/settings.py     # Environment config
├── models/schemas.py      # Pydantic models
├── services/
│   ├── research_service.py      # Tavily research
│   ├── qualification_service.py # LLM qualification
│   └── lead_service.py          # Orchestration
├── database/
│   ├── database.py        # SQLAlchemy setup
│   └── repository.py      # CRUD operations
├── prompts/               # LLM prompts
└── utils/validators.py    # Input validation
```
