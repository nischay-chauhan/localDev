"""
LangGraph Workflow: The core state machine for LocalDev.

This module defines the workflow graph that orchestrates the autonomous
coding agent. The graph flows through:
    Architect → Coder → Reviewer → File Writer → Syntax Checker
    
With conditional edges for error recovery and looping.
"""

from langgraph.graph import StateGraph, END
from state import DevState


def placeholder_node(state: DevState) -> dict:
    """
    Temporary placeholder node for testing the graph structure.
    
    This will be replaced with actual agent nodes in subsequent commits.
    """
    print(f"Processing task: {state['task']}")
    print(f"File plan: {state['file_plan']}")
    print(f"Current file: {state['current_file']}")
    print(f"Completed: {state['completed_files']}")
    return {"task": state["task"]}


def build_graph() -> StateGraph:
    """
    Construct the LocalDev workflow graph.
    
    Returns:
        A compiled StateGraph ready for execution.
    """
    workflow = StateGraph(DevState)
    
    workflow.add_node("start", placeholder_node)
    
    workflow.set_entry_point("start")
    workflow.add_edge("start", END)
    
    return workflow


app = build_graph().compile()


def visualize_graph(filename: str = "graph.png") -> None:
    """
    Generate a visual representation of the workflow graph.
    
    Args:
        filename: Output filename for the PNG visualization
    """
    try:
        graph_image = app.get_graph().draw_mermaid_png()
        with open(filename, "wb") as f:
            f.write(graph_image)
        print(f"Graph visualization saved to {filename}")
    except Exception as e:
        print(f"Could not generate graph visualization: {e}")
        print("   Install pygraphviz or use app.get_graph().draw_mermaid() for text output")
