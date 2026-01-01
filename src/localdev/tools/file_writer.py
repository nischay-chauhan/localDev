"""File writer tool that saves generated code to disk."""

import os

from ..state import DevState


def file_writer_node(state: DevState) -> dict:
    if not state["current_file"]:
        return {"task": state["task"]}
    
    filename = state["current_file"]
    code = state["generated_code"]
    
    os.makedirs("output", exist_ok=True)
    filepath = f"output/{filename}"
    
    with open(filepath, "w") as f:
        f.write(code)
    
    print(f"Wrote {filepath}")
    return {"completed_files": [filename], "review_feedback": None}
