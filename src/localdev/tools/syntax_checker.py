"""Syntax checker tool that validates Python files."""

import subprocess

from ..state import DevState


def syntax_checker_node(state: DevState) -> dict:
    if not state["current_file"]:
        return {"task": state["task"]}
    
    filename = state["current_file"]
    filepath = f"output/{filename}"
    
    if not filename.endswith(".py"):
        print(f"Skipping syntax check for non-Python file: {filename}")
        return {"review_feedback": None}
    
    try:
        result = subprocess.run(
            ["python", "-m", "py_compile", filepath],
            capture_output=True,
            text=True,
            timeout=10
        )
        
        if result.returncode == 0:
            print(f"Syntax OK for {filename}")
            return {"review_feedback": None}
        else:
            error = result.stderr
            print(f"Syntax error in {filename}: {error}")
            return {"review_feedback": f"Syntax error: {error}", "error_count": 1}
            
    except subprocess.TimeoutExpired:
        return {"review_feedback": "Timeout during syntax check", "error_count": 1}
    except FileNotFoundError:
        return {"review_feedback": f"File not found: {filepath}", "error_count": 1}
