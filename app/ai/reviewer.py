import os
from langchain_huggingface import HuggingFaceEndpoint
from langchain_core.prompts import PromptTemplate

def analyze_code_diff(diff_text: str) -> str:
    """
    Takes a Git diff string, passes it through a LangChain prompt, 
    and returns an automated code review from a HuggingFace LLM.
    """

    llm = HuggingFaceEndpoint(
        repo_id="mistralai/Mistral-7B-Instruct-v0.3",
        task="text-generation",
        max_new_tokens=512,
        temperature=0.1,
        do_sample=False,
        huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY")
    )

    template = """You are a strict Senior Software Engineer reviewing a Pull Request.
    Analyze the following code diff for bugs, time-complexity issues, or bad practices.
    Do not hallucinate. Keep your review concise and format it in Markdown.

    Code Diff:
    {diff}

    Review:"""

    prompt = PromptTemplate.from_template(template)
    
    chain = prompt | llm

    response = chain.invoke({"diff": diff_text})
    
    return response.strip()