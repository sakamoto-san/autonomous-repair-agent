# Autonomous Repair Agent

A lightweight backend service that listens to GitHub Pull Request webhooks and automatically posts code reviews using an LLM. 

Built quickly as a training project, this agent intercepts newly opened PRs, extracts the code diffs, and passes them to a Hugging Face model to check for bad practices, time complexity issues, and security flaws.

## Tech Stack
* **Python 3**
* **FastAPI / Uvicorn:** For handling the webhook routing.
* **PyGithub:** To authenticate and post issue comments directly to the PR thread.
* **LangChain & Hugging Face:** Uses the `Qwen2.5-Coder-32B-Instruct` model via the direct chat completions API for code analysis.
* **Ngrok:** For exposing the local server to GitHub's webhooks.

## Setup Instructions

1. **Clone and install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Environment Variables:**
   Create a `.env` file in the root directory with your API keys:
   ```text
   GITHUB_TOKEN=ghp_your_token_here
   HUGGINGFACE_API_KEY=hf_your_token_here
   ```

3. **Run the Server:**
   ```bash
   uvicorn app.main:app --reload
   ```

4. **Expose with Ngrok:**
   ```bash
   ngrok http 8000
   ```
   *Take the forwarding URL and add `/api/v1/github-webhook` to configure it in your GitHub repository webhook settings.*

## How it Works
Whenever a PR is opened, reopened, or synchronized, GitHub sends a POST payload to the local FastAPI server. The server pulls the patch diff, prompts the Qwen-Coder model to analyze it, and uses the GitHub REST API to post the Markdown-formatted review back into the PR discussion.