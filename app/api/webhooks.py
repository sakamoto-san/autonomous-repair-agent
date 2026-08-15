from fastapi import APIRouter, Request, HTTPException
import logging

logger = logging.getLogger("uvicorn.error")
router = APIRouter()

@router.post("/github-webhook")
async def receive_github_webhook(request: Request):
    """
    Receives webhook events from GitHub.
    """
    try:
        payload = await request.json()
        
        event_type = request.headers.get("X-GitHub-Event")
        
        logger.info(f"Received event: {event_type}")

        if event_type == "pull_request":
            action = payload.get("action")
            
            if action == "opened":
                repo_name = payload["repository"]["full_name"]
                pr_number = payload["pull_request"]["number"]
                
                logger.info(f"Action: Opened. Repo: {repo_name}, PR: {pr_number}")
                
                return {"status": "success", "message": f"Processing PR {pr_number} on {repo_name}"}
            
            else:
                 logger.info(f"Ignoring PR action: {action}")
                 return {"status": "ignored", "message": f"Action '{action}' ignored."}

        return {"status": "ignored", "message": "Not a pull_request event"}

    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")