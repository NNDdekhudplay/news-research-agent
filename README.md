# News Research Agent

A multi-agent Python pipeline that takes a topic, searches live news, analyzes the results, and writes a structured report — all in one command.

Built as a portfolio demo for freelance work. Showcases a clean 4-agent architecture using OpenAI + DuckDuckGo.

## Architecture

```
User Input (topic)
      │
      ▼
OrchestratorAgent  — generates 3 focused search queries via gpt-4o-mini
      │
      ▼
ResearcherAgent    — searches DuckDuckGo News (no API key needed)
      │
      ▼
AnalystAgent       — extracts key facts, trends, names, sentiment via gpt-4o-mini
      │
      ▼
WriterAgent        — writes a 400-500 word structured report via gpt-4o-mini
      │
      ▼
Final Report (printed in terminal with rich formatting)
```

## Setup

**1. Clone and enter the project directory:**
```bash
git clone <repo-url>
cd news-research-agent
```

**2. Create a virtual environment and activate it:**
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install -r requirements.txt
```

**4. Set up your API key:**
```bash
cp .env.example .env
```
Open `.env` and replace `your-key-here` with your actual OpenAI API key.

## How to Run

```bash
python main.py
```

You will be prompted to enter a topic. Example topics:
- `AI regulation in Europe`
- `Electric vehicle market 2025`
- `OpenAI GPT-5 release`

The pipeline runs automatically and prints the final report in the terminal.

## Requirements

- Python 3.10+
- OpenAI API key (gpt-4o-mini model)
- Internet connection (for DuckDuckGo news search)

## File Structure

```
news-research-agent/
├── .env.example          # API key template
├── .gitignore
├── requirements.txt
├── README.md
├── main.py               # Entry point — runs the full pipeline
└── agents/
    ├── __init__.py
    ├── orchestrator.py   # Generates search queries
    ├── researcher.py     # Searches DuckDuckGo News
    ├── analyst.py        # Extracts insights via LLM
    └── writer.py         # Writes the final report via LLM
```
