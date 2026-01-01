"""Reviewer agent that critiques generated code with human-in-the-loop."""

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
    
    print(f"\nReview feedback for {filename}:\n{feedback}\n")
    
    # Human-in-the-loop: allow user to override
    user_input = input("Accept AI feedback? (y/n/custom): ").strip().lower()
    
    if user_input == "n":
        print("Overriding: Marking as approved.")
        return {"review_feedback": None}
    elif user_input not in ("y", ""):
        feedback = user_input
        print(f"Using custom feedback: {feedback}")
    
    return {"review_feedback": feedback, "error_count": 1}
