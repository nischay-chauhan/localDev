"""
DevState: The shared state for the LocalDev autonomous coding agent.

This TypedDict defines the "memory" that flows through all nodes in the graph.
It tracks the project plan, current progress, and error recovery state.
"""

from typing import List, TypedDict, Annotated
import operator


class DevState(TypedDict):
    """
    The state schema for the LocalDev workflow.
    
    Attributes:
        task: User prompt describing what to build (e.g., "Create a Snake game")
        file_plan: List of filenames the architect has planned to create
        current_file: The file currently being worked on (None when done)
        generated_code: The code content generated for the current file
        review_feedback: Feedback from reviewer or syntax checker (None if passed)
        completed_files: List of files successfully written to disk
        error_count: Number of retry attempts (auto-increments via Annotated)
    """
    task: str
    file_plan: List[str]
    current_file: str | None
    generated_code: str
    review_feedback: str | None
    completed_files: Annotated[List[str], operator.add] 
    error_count: Annotated[int, operator.add]


def create_initial_state(task: str) -> DevState:
    """
    Factory function to create a fresh initial state.
    
    Args:
        task: The user's project description
        
    Returns:
        A properly initialized DevState dictionary
    """
    return DevState(
        task=task,
        file_plan=[],
        current_file=None,
        generated_code="",
        review_feedback=None,
        completed_files=[],
        error_count=0
    )
