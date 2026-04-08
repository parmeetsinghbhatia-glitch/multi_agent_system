# ADK Multi-Agent Orchestrator

An enterprise-grade autonomous API designed using **Model Context Protocol (MCP)**, **AlloyDB AI**, and **Google GenAI**. This system demonstrates complex multi-agent reasoning, seamlessly delegating user intents to specialized tools (Task Manager, Calendar Assistant, Notes Handler).

## Technologies Used
- **Agent Framework:** ADK / Gemini 2.5 Flash
- **Tool Protocol:** Model Context Protocol (FastMCP)
- **Database:** Google Cloud AlloyDB AI (PostgreSQL + pgvector)
- **API Framework:** FastAPI (Python)

## Setup & Local Execution
1. Clone this repository.
2. Initialize virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and fill in your Gemini API Key and AlloyDB credentials. (Note: The system gracefully defaults to a local mock mode if credentials are missing).
4. Run the API:
   ```bash
   uvicorn main:app --reload
   ```

## Cloud Run Deployment
This project includes a `Dockerfile` ready for Google Cloud Run deployment.
```bash
gcloud run deploy multi-agent-api --source . --port 8080 --allow-unauthenticated
```
