"""DevState: The shared state for the LocalDev workflow."""

from typing import List, TypedDict, Annotated
import operator


class DevState(TypedDict):
    task: str
    file_plan: List[str]
    current_file: str | None
    generated_code: str
    review_feedback: str | None
    completed_files: Annotated[List[str], operator.add]
    error_count: Annotated[int, operator.add]


def create_initial_state(task: str) -> DevState:
    return DevState(
        task=task,
        file_plan=[],
        current_file=None,
        generated_code="",
        review_feedback=None,
        completed_files=[],
        error_count=0
    )
