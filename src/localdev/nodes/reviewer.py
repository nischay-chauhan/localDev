"""Reviewer agent that critiques generated code."""

from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from ..state import DevState


llm = ChatOllama(model="qwen2.5-coder", temperature=0)


def reviewer_node(state: DevState) -> dict:
    code = state["generated_code"]
    filename = state["current_file"]
    
    prompt = ChatPromptTemplate.from_template(
        """You are a Code Reviewer. Review this code for {filename} in project {task}.
Code:
{code}

Check for: missing imports, logical errors, best practices.
If good: Respond "APPROVED".
If issues: Respond with detailed feedback to fix (e.g., "Add import X; Fix loop Y")."""
    )
    
    chain = prompt | llm
    feedback = chain.invoke({
        "filename": filename,
        "task": state["task"],
        "code": code
    }).content
    
    if "APPROVED" in feedback.upper():
        print(f"Review passed for {filename}")
        return {"review_feedback": None}
    else:
        print(f"Review feedback for {filename}: {feedback}")
        return {"review_feedback": feedback, "error_count": 1}
