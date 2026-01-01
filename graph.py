"""LangGraph workflow for the LocalDev autonomous coding agent."""

from langgraph.graph import StateGraph, END

from state import DevState
from nodes import architect_node


def build_graph() -> StateGraph:
    """Construct and return the LocalDev workflow graph."""
    workflow = StateGraph(DevState)
    
    workflow.add_node("architect", architect_node)
    
    workflow.set_entry_point("architect")
    workflow.add_edge("architect", END)
    
    return workflow


app = build_graph().compile()


def visualize_graph(filename: str = "graph.png") -> None:
    """Generate a PNG visualization of the workflow graph."""
    try:
        graph_image = app.get_graph().draw_mermaid_png()
        with open(filename, "wb") as f:
            f.write(graph_image)
        print(f"Graph saved to {filename}")
    except Exception as e:
        print(f"Could not generate graph: {e}")
