"""Coder agent that generates code for each file."""

from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from ..state import DevState


llm = ChatOllama(model="qwen2.5-coder", temperature=0)


def coder_node(state: DevState) -> dict:
    remaining_files = [f for f in state["file_plan"] if f not in state["completed_files"]]
    
    if not remaining_files:
        print("All files coded!")
        return {"current_file": None}
    
    target_file = remaining_files[0]
    feedback = state.get("review_feedback") or "No previous feedback."
    
    prompt = ChatPromptTemplate.from_template(
        """You are a Python Developer.
Task: Write the code for '{target_file}' as part of the project: {task}.

Previous feedback to fix: {feedback}

Return ONLY the code. No explanations or markdown."""
    )
    
    chain = prompt | llm
    code = chain.invoke({
        "target_file": target_file,
        "task": state["task"],
        "feedback": feedback
    }).content
    
    print(f"Generated code for {target_file}: {code[:100]}...")
    return {"current_file": target_file, "generated_code": code, "review_feedback": None}
