"""LangGraph workflow for LocalDev."""

from langgraph.graph import StateGraph, END

from .state import DevState
from .nodes import architect_node, coder_node, reviewer_node
from .tools import file_writer_node, syntax_checker_node


MAX_RETRIES = 3


def should_continue_coding(state: DevState) -> str:
    if state["current_file"]:
        return "reviewer"
    return "end"


def route_after_review(state: DevState) -> str:
    if state.get("review_feedback"):
        return "coder"
    return "writer"


def route_after_check(state: DevState) -> str:
    if state.get("review_feedback"):
        if state["error_count"] >= MAX_RETRIES:
            print(f"Max retries ({MAX_RETRIES}) exceeded. Skipping file.")
            return "coder"
        return "coder"
    return "coder"


def build_graph() -> StateGraph:
    workflow = StateGraph(DevState)
    
    workflow.add_node("architect", architect_node)
    workflow.add_node("coder", coder_node)
    workflow.add_node("reviewer", reviewer_node)
    workflow.add_node("writer", file_writer_node)
    workflow.add_node("checker", syntax_checker_node)
    
    workflow.set_entry_point("architect")
    workflow.add_edge("architect", "coder")
    
    workflow.add_conditional_edges(
        "coder",
        should_continue_coding,
        {"reviewer": "reviewer", "end": END}
    )
    
    workflow.add_conditional_edges(
        "reviewer",
        route_after_review,
        {"coder": "coder", "writer": "writer"}
    )
    
    workflow.add_edge("writer", "checker")
    
    workflow.add_conditional_edges(
        "checker",
        route_after_check,
        {"coder": "coder", "end": END}
    )
    
    return workflow


app = build_graph().compile()


def save_graph_visualization(output_dir: str = "docs") -> None:
    import os
    os.makedirs(output_dir, exist_ok=True)
    
    try:
        graph_png = app.get_graph().draw_mermaid_png()
        filepath = f"{output_dir}/workflow_graph.png"
        with open(filepath, "wb") as f:
            f.write(graph_png)
        print(f"Graph saved to {filepath}")
    except Exception as e:
        print(f"Could not save graph image: {e}")
        
    try:
        mermaid_str = app.get_graph().draw_mermaid()
        filepath = f"{output_dir}/workflow_graph.md"
        with open(filepath, "w") as f:
            f.write("# LocalDev Workflow Graph\n\n")
            f.write("```mermaid\n")
            f.write(mermaid_str)
            f.write("\n```\n")
        print(f"Mermaid diagram saved to {filepath}")
    except Exception as e:
        print(f"Could not save mermaid diagram: {e}")
