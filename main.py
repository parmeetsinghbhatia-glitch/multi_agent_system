from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

# Import our Multi-Agent Workflow
from agent import run_multi_agent_workflow

app = FastAPI(
    title="ADK / MCP Multi-Agent System",
    description="An enterprise-grade autonomous API backed by AlloyDB AI and Gemini.",
    version="1.0.0"
)

class AgentRequest(BaseModel):
    prompt: str

@app.post("/execute")
async def execute_workflow(request: AgentRequest):
    """
    Main endpoint for submitting multi-step prompts to the multi-agent system.
    """
    try:
        result = await run_multi_agent_workflow(request.prompt)
        return {"status": "success", "response": result}
    except Exception as e:
        return {"status": "error", "message": str(e)}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
