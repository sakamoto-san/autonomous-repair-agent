from fastapi import FastAPI
import uvicorn
from dotenv import load_dotenv
from app.api import webhooks

load_dotenv()

app = FastAPI(
    title="Autonomous Repair Agent",
    description="AI-driven code review and repair webhook server",
    version="1.0.0"
)

app.include_router(webhooks.router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    """Simple health check endpoint."""
    return {"status": "active", "message": "Autonomous Repair Agent is online"}

if __name__ == "__main__":
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=True)