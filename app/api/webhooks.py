import os
from fastapi import APIRouter, Request, HTTPException
from github import Github
import logging
from app.ai.reviewer import analyze_code_diff

logger = logging.getLogger("uvicorn.error")
router = APIRouter()

@router.post("/github-webhook")
async def receive_github_webhook(request: Request):
    try:
        payload = await request.json()
        event_type = request.headers.get("X-GitHub-Event")
        logger.info(f"Received event: {event_type}")

        if event_type == "pull_request":
            action = payload.get("action")
            
            if action in ["opened", "reopened", "synchronize"]:
                repo_name = payload["repository"]["full_name"]
                pr_number = payload["pull_request"]["number"]
                logger.info(f"Processing PR {pr_number} on {repo_name}")

                gh_token = os.getenv("GITHUB_TOKEN")
                g = Github(gh_token)
                repo = g.get_repo(repo_name)
                pr = repo.get_pull(pr_number)

                diff_text = ""
                for file in pr.get_files():
                    diff_text += f"File: {file.filename}\n"
                    diff_text += f"{file.patch}\n\n"

                if not diff_text.strip() or diff_text == "None":
                     logger.info("No code changes found to review.")
                     return {"status": "success", "message": "No code changes found."}

                logger.info("Analyzing code with AI...")
                ai_review = analyze_code_diff(diff_text)

                logger.info("Posting review to GitHub...")
                pr.create_issue_comment(f"🤖 **Autonomous AI Reviewer:**\n\n{ai_review}")

                return {"status": "success", "message": "Review posted successfully"}
            
            else:
                 return {"status": "ignored", "message": f"Action '{action}' ignored."}

        return {"status": "ignored", "message": "Not a pull_request event"}

    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")