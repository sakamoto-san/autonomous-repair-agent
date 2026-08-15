import os
import requests
from langchain_core.prompts import PromptTemplate

def analyze_code_diff(diff_text: str) -> str:
    template = """You are a strict Senior Software Engineer reviewing a Pull Request.
    Analyze the following code diff for bugs, time-complexity issues, or bad practices.
    Keep your review concise and format it in Markdown.
    
    Code Diff:
    {diff}"""
    
    prompt = PromptTemplate.from_template(template)
    formatted_prompt = prompt.format(diff=diff_text)
    
    url = "https://router.huggingface.co/v1/chat/completions"
    
    headers = {
        "Authorization": f"Bearer {os.getenv('HUGGINGFACE_API_KEY')}",
        "Content-Type": "application/json"
    }
    
    payload = {
        "model": "Qwen/Qwen2.5-Coder-32B-Instruct",
        "messages": [{"role": "user", "content": formatted_prompt}],
        "max_tokens": 512,
        "temperature": 0.1
    }
    
    response = requests.post(url, headers=headers, json=payload)
    
    if response.status_code == 200:
        return response.json()["choices"][0]["message"]["content"].strip()
    else:
        return f"AI Error: {response.text}"