"""LangGraph workflow for LocalDev."""

from langgraph.graph import StateGraph, END

from .state import DevState
from .nodes import architect_node, coder_node, reviewer_node


def build_graph() -> StateGraph:
    workflow = StateGraph(DevState)
    
    workflow.add_node("architect", architect_node)
    workflow.add_node("coder", coder_node)
    workflow.add_node("reviewer", reviewer_node)
    
    workflow.set_entry_point("architect")
    workflow.add_edge("architect", "coder")
    workflow.add_edge("coder", "reviewer")
    workflow.add_edge("reviewer", END)
    
    return workflow


app = build_graph().compile()
