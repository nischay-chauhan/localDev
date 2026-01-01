"""Agent nodes for the LocalDev workflow."""

import json
from typing import List

from langchain_community.chat_models import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from pydantic import BaseModel, Field

from state import DevState


llm = ChatOllama(model="qwen2.5-coder", temperature=0)


class FilePlan(BaseModel):
    """Structured output for the architect's file plan."""
    files: List[str] = Field(description="List of filenames needed for the project")


def architect_node(state: DevState) -> dict:
    """
    Architect agent that analyzes the task and creates a file plan.
    Uses Pydantic parser for reliable JSON extraction.
    """
    parser = PydanticOutputParser(pydantic_object=FilePlan)
    
    prompt = ChatPromptTemplate.from_template(
        """You are a Lead Software Architect.
Goal: {task}

Return a JSON object with a list of filenames needed to build this project.
Keep it minimal - only essential files.

Example output: {{"files": ["main.py", "game.py", "requirements.txt"]}}

{format_instructions}"""
    )
    
    chain = prompt | llm | parser
    
    try:
        result = chain.invoke({
            "task": state["task"],
            "format_instructions": parser.get_format_instructions()
        })
        files = result.files
    except Exception as e:
        print(f"Parser failed, attempting raw JSON extraction: {e}")
        response = llm.invoke(prompt.format(
            task=state["task"],
            format_instructions=parser.get_format_instructions()
        ))
        try:
            data = json.loads(response.content)
            files = data.get("files", [])
        except json.JSONDecodeError:
            files = ["main.py"]
    
    print(f"Planned files: {files}")
    return {"file_plan": files}
